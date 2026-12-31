"""
Backtesting API routes.
"""
from datetime import date, timedelta

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Backtest, MLModel, Stock
from app.schemas import BacktestRequest, BacktestResponse, EquityPoint
from app.services.market_data import MarketDataService, resolve_symbol
from app.ml.train import ModelPredictor
from app.ml.features import build_features
from app.backtesting.engine import run_backtest
from app.logging_config import get_logger

import pandas as pd
from pathlib import Path

logger = get_logger(__name__)
router = APIRouter(prefix="/api/backtest", tags=["backtesting"])

_market_svc = MarketDataService()


@router.post("", response_model=BacktestResponse)
def run_backtest_endpoint(req: BacktestRequest, db: Session = Depends(get_db)):
    """
    Run historical backtest for a given model and date range.
    Uses chronological data only — no future look-ahead.
    """
    symbol = resolve_symbol(req.symbol)
    ml_model = db.query(MLModel).get(req.model_id)
    if not ml_model:
        raise HTTPException(status_code=404, detail="Model not found")

    if not ml_model.artifact_path or not Path(ml_model.artifact_path).exists():
        raise HTTPException(status_code=422, detail="Model artifact not found. Please train the model first.")

    # Fetch historical data for backtest period (add extra for feature warmup)
    warmup_start = req.start_date - timedelta(days=300)
    try:
        df_raw, _ = _market_svc.fetch(symbol, warmup_start, req.end_date)
    except ValueError as e:
        raise HTTPException(status_code=422, detail=str(e))

    # Generate predictions for the backtest period using the trained model
    predictor = ModelPredictor(ml_model.artifact_path)

    # Get price series for the actual backtest period only
    backtest_df = df_raw[df_raw.index.date >= req.start_date]
    if len(backtest_df) < 10:
        raise HTTPException(status_code=422, detail="Not enough data in the selected backtest period.")

    # Build features once (all features strictly use past data, no lookahead bias)
    feat_df = build_features(df_raw, include_sentiment=(ml_model.feature_set == "market+sentiment"))
    for col in predictor.feature_cols:
        if col not in feat_df.columns:
            feat_df[col] = 0.0
    feature_cols = list(predictor.feature_cols)

    # Generate one prediction per day
    raw_preds: list[tuple[pd.Timestamp, float | None, str | None]] = []
    for d in backtest_df.index:
        if d in feat_df.index:
            try:
                row_features = feat_df.loc[[d], feature_cols].values
                X_scaled = predictor.scaler.transform(row_features)
                if predictor.model_type in ("lstm", "gru"):
                    available_data = df_raw[df_raw.index <= d]
                    preds = predictor.predict_next_n(available_data, n=1)
                    raw_preds.append((d, None, preds[0].get("direction", "HOLD") if preds else "HOLD"))
                else:
                    pred = float(predictor.model.predict(X_scaled)[0])
                    raw_preds.append((d, pred, None))
            except Exception as exc:
                logger.warning("Backtest day prediction failed", date=str(d), error=str(exc))
                raw_preds.append((d, None, "HOLD"))
        else:
            raw_preds.append((d, None, "HOLD"))

    # Convert raw predictions to UP / DOWN directions
    directions = []
    valid_preds = [p for _, p, _ in raw_preds if p is not None]
    last_close_ref = float(backtest_df["Close"].iloc[0]) if len(backtest_df) > 0 else 1.0
    # Detect scale/currency mismatch (e.g., legacy USD model tested on INR prices)
    scale_mismatch = (
        predictor.task == "regression"
        and len(valid_preds) > 0
        and abs(valid_preds[0] - last_close_ref) / max(last_close_ref, 1e-9) > 0.35
    )

    prev_pred: float | None = None
    for d, pred, preset_dir in raw_preds:
        if preset_dir is not None:
            directions.append(preset_dir)
        elif pred is not None:
            if predictor.task == "regression":
                if scale_mismatch:
                    direction = "UP" if (prev_pred is not None and pred > prev_pred) else "DOWN"
                else:
                    last_price = float(df_raw.loc[d, "Close"]) if "Close" in df_raw.columns else pred
                    direction = "UP" if pred > last_price else "DOWN"
                prev_pred = pred
            else:
                direction = "UP" if (pred == 1 or pred > 0.5) else "DOWN"
            directions.append(direction)
        else:
            directions.append("HOLD")

    # Map "HOLD" to "DOWN" (stay flat)
    mapped_directions = ["UP" if d == "UP" else "DOWN" for d in directions]

    # Run backtest engine
    price_series = backtest_df["Close"]
    results = run_backtest(price_series, mapped_directions)

    # Store in DB
    stock = db.query(Stock).filter(Stock.symbol == symbol).first()
    if not stock:
        stock = Stock(symbol=symbol)
        db.add(stock)
        db.flush()

    bt = Backtest(
        stock_symbol=symbol,
        model_id=req.model_id,
        start_date=req.start_date,
        end_date=req.end_date,
        strategy=req.strategy,
        total_trades=results["total_trades"],
        win_rate=results["win_rate"],
        cumulative_return=results["cumulative_return"],
        max_drawdown=results["max_drawdown"],
        sharpe_ratio=results["sharpe_ratio"],
        equity_curve=results["equity_curve"],
        trade_log=results["trade_log"][:100],  # cap to avoid huge JSON
    )
    db.add(bt)
    db.commit()
    db.refresh(bt)

    equity_pts = [
        EquityPoint(
            date=ep["date"],
            equity=ep["equity"],
            cumulative_return=ep["cumulative_return"],
        )
        for ep in results["equity_curve"]
    ]

    return BacktestResponse(
        id=bt.id,
        symbol=symbol,
        model_id=req.model_id,
        start_date=req.start_date,
        end_date=req.end_date,
        strategy=req.strategy,
        total_trades=results["total_trades"],
        win_rate=results["win_rate"],
        cumulative_return=results["cumulative_return"],
        max_drawdown=results["max_drawdown"],
        sharpe_ratio=results["sharpe_ratio"],
        equity_curve=equity_pts,
        created_at=bt.created_at,
    )


@router.get("/{backtest_id}")
def get_backtest(backtest_id: int, db: Session = Depends(get_db)):
    bt = db.query(Backtest).get(backtest_id)
    if not bt:
        raise HTTPException(status_code=404, detail="Backtest not found")
    return {
        "id": bt.id,
        "symbol": bt.stock_symbol,
        "model_id": bt.model_id,
        "start_date": bt.start_date.isoformat(),
        "end_date": bt.end_date.isoformat(),
        "strategy": bt.strategy,
        "total_trades": bt.total_trades,
        "win_rate": bt.win_rate,
        "cumulative_return": bt.cumulative_return,
        "max_drawdown": bt.max_drawdown,
        "sharpe_ratio": bt.sharpe_ratio,
        "equity_curve": bt.equity_curve,
        "disclaimer": (
            "This is an educational backtest. It does not account for transaction costs, "
            "slippage, taxes, or real-world execution. Past performance does not indicate future results."
        ),
        "created_at": bt.created_at.isoformat(),
    }
