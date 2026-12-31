"""
Presentation Generator for AI Stock Market Forecasting Platform
Creates a professional 16:9 widescreen dark-mode presentation with comprehensive Hinglish explanations.
"""
import os
import sys
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

# Initialize Presentation
prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)

# Color Palette (Modern Fintech Dark Theme)
BG_COLOR = RGBColor(11, 19, 43)        # #0B132B Deep Slate Navy
CARD_BG = RGBColor(26, 38, 57)        # #1A2639 Panel Background
CARD_BORDER = RGBColor(45, 62, 80)    # #2D3E50 Border Outline
TEXT_PRIMARY = RGBColor(248, 250, 252)# White #F8FAFC
TEXT_MUTED = RGBColor(148, 163, 184)  # Light Slate #94A3B8
TEXT_DARK = RGBColor(203, 213, 225)   # Body Text #CBD5E1

CYAN = RGBColor(56, 189, 248)         # #38BDF8 Sky Cyan
GREEN = RGBColor(16, 185, 129)        # #10B981 Emerald
PURPLE = RGBColor(168, 85, 247)       # #A855F7 Purple Accent
AMBER = RGBColor(245, 158, 11)        # #F59E0B Amber
ROSE = RGBColor(244, 63, 94)          # #F43F5E Coral Rose

def set_slide_background(slide):
    """Sets a rich dark background for the slide."""
    bg_shape = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(7.5)
    )
    bg_shape.fill.solid()
    bg_shape.fill.fore_color.rgb = BG_COLOR
    bg_shape.line.fill.background()
    return bg_shape

def add_header(slide, tag_text, title_text, subtitle_text=""):
    """Adds a modern standardized header with tag, title, and subtitle."""
    header_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.4), Inches(11.733), Inches(1.2))
    tf = header_box.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0

    # Tag / Category
    p_tag = tf.paragraphs[0]
    p_tag.text = tag_text.upper()
    p_tag.font.size = Pt(10)
    p_tag.font.bold = True
    p_tag.font.color.rgb = CYAN
    p_tag.space_after = Pt(2)

    # Title
    p_title = tf.add_paragraph()
    p_title.text = title_text
    p_title.font.size = Pt(22)
    p_title.font.bold = True
    p_title.font.color.rgb = TEXT_PRIMARY
    p_title.space_after = Pt(2)

    # Subtitle
    if subtitle_text:
        p_sub = tf.add_paragraph()
        p_sub.text = subtitle_text
        p_sub.font.size = Pt(11)
        p_sub.font.color.rgb = TEXT_MUTED

def add_card(slide, left, top, width, height, title, items, badge_color=CYAN, badge_text=""):
    """Creates a stylized panel card with bullet items."""
    # Outer card shape
    card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
    card.fill.solid()
    card.fill.fore_color.rgb = CARD_BG
    card.line.color.rgb = CARD_BORDER
    card.line.width = Pt(1)

    # Content
    tb = slide.shapes.add_textbox(left + Inches(0.25), top + Inches(0.2), width - Inches(0.5), height - Inches(0.4))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0

    # Card Title
    p_title = tf.paragraphs[0]
    p_title.text = title
    p_title.font.size = Pt(14)
    p_title.font.bold = True
    p_title.font.color.rgb = badge_color
    p_title.space_after = Pt(8)

    # Items
    for item in items:
        p = tf.add_paragraph()
        p.space_after = Pt(6)
        if isinstance(item, tuple):
            label, desc = item
            run_lbl = p.add_run()
            run_lbl.text = "• " + label + ": "
            run_lbl.font.bold = True
            run_lbl.font.size = Pt(10)
            run_lbl.font.color.rgb = TEXT_PRIMARY

            run_desc = p.add_run()
            run_desc.text = desc
            run_desc.font.size = Pt(9.5)
            run_desc.font.color.rgb = TEXT_DARK
        else:
            run = p.add_run()
            run.text = "• " + item
            run.font.size = Pt(9.5)
            run.font.color.rgb = TEXT_DARK

# ==============================================================================
# SLIDE 1: TITLE SLIDE
# ==============================================================================
slide1 = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_background(slide1)

# Decorative Glow shape
glow = slide1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(1.2), Inches(11.733), Inches(5.0))
glow.fill.solid()
glow.fill.fore_color.rgb = CARD_BG
glow.line.color.rgb = CYAN
glow.line.width = Pt(2)

tb = slide1.shapes.add_textbox(Inches(1.2), Inches(1.6), Inches(10.9), Inches(4.2))
tf = tb.text_frame
tf.word_wrap = True

p_badge = tf.paragraphs[0]
p_badge.text = "AI & QUANTITATIVE FINANCE PLATFORM"
p_badge.font.size = Pt(13)
p_badge.font.bold = True
p_badge.font.color.rgb = CYAN
p_badge.space_after = Pt(10)

p_main = tf.add_paragraph()
p_main.text = "Stock Market Prediction &\nTrading Intelligence Platform"
p_main.font.size = Pt(32)
p_main.font.bold = True
p_main.font.color.rgb = TEXT_PRIMARY
p_main.space_after = Pt(12)

p_desc = tf.add_paragraph()
p_desc.text = "End-to-End Financial Intelligence System: Multi-Horizon Machine Learning, Explainable AI (SHAP), Real-Time NLP News Sentiment Analysis & Quantitative Backtesting Engine."
p_desc.font.size = Pt(13)
p_desc.font.color.rgb = TEXT_MUTED
p_desc.space_after = Pt(20)

p_info = tf.add_paragraph()
p_info.text = "Tech Stack: React 18 • TypeScript • FastAPI • PyTorch • XGBoost • SHAP • Yahoo Finance • Docker"
p_info.font.size = Pt(11)
p_info.font.bold = True
p_info.font.color.rgb = GREEN

# ==============================================================================
# SLIDE 2: PROBLEM STATEMENT & PROJECT VISION
# ==============================================================================
slide2 = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_background(slide2)
add_header(slide2, "PROJECT OVERVIEW & MOTIVATION", "Stock Market Ki Challenges & Hamara AI Solution", "Traditional Trading vs Data-Driven Quantitative Intelligence")

add_card(
    slide2, Inches(0.8), Inches(1.8), Inches(3.7), Inches(5.1),
    "1. Market Ki Real Problems",
    [
        ("Emotional Trading", "Retail traders emotions (FOMO, Greed, Fear) ke basis par trade karte hain aur capital lose karte hain."),
        ("Noisy & Complex Data", "Hazaron stocks ka technical data, candlestick patterns aur moving averages manually track karna impossible hai."),
        ("Unstructured News Impact", "Live news aur corporate announcements market sentiment ko instant change karte hain, jise aam trader track nahi kar pata."),
        ("Unverified Strategies", "Traders bina past performance aur risk metrics (Drawdown, Sharpe Ratio) check kiye paisa laga dete hain.")
    ],
    ROSE
)

add_card(
    slide2, Inches(4.8), Inches(1.8), Inches(3.7), Inches(5.1),
    "2. Hamara AI Solution",
    [
        ("Data-Driven Forecasts", "Historical OHLCV data aur mathematical technical indicators par trained Machine Learning models se future price predict hoti hai."),
        ("Multi-Horizon Output", "1 Din se lekar 30 Din aage tak ka dynamic price trajectory generate hota hai."),
        ("Automated NLP Sentiment", "Live market news ko FinBERT aur VADER se process karke exact bullish/bearish score (+1.0 to -1.0) nikala jata hai."),
        ("Institutional Backtesting", "Strategy ko historical data par test karke exact Win Rate aur Maximum Drawdown check kiya jata hai.")
    ],
    CYAN
)

add_card(
    slide2, Inches(8.8), Inches(1.8), Inches(3.7), Inches(5.1),
    "3. Key Platform Highlights",
    [
        ("100% Free & Live Data", "Yahoo Finance Search & Google News RSS se bina kisi paid API key ke live stock data aur news aati hai."),
        ("Global & Indian Stocks", "US Stocks (AAPL, NVDA, TSLA) aur Indian NSE Stocks (RELIANCE.NS, TCS.NS) dono fully supported hain."),
        ("Zero-Dependency Fallback", "Serverless cloud environments ke liye pure-NumPy based custom ML engine built-in hai."),
        ("Complete Transparency", "Explainable AI (SHAP) batata hai ki model ne ye forecast kyu kiya, eliminating 'Black Box AI'.")
    ],
    GREEN
)

# ==============================================================================
# SLIDE 3: SYSTEM ARCHITECTURE & TECH STACK
# ==============================================================================
slide3 = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_background(slide3)
add_header(slide3, "HIGH-LEVEL ARCHITECTURE", "Platform Ka Complete Technical Architecture", "Frontend, Backend, AI Engine aur Database Kaise Aapas Me Interact Karte Hain")

add_card(
    slide3, Inches(0.8), Inches(1.8), Inches(3.7), Inches(5.1),
    "Client / Presentation Layer",
    [
        ("React 18 & TypeScript", "Component-based architecture jo fast, type-safe aur responsive user experience provide karti hai."),
        ("Vite Build Tool", "Sub-second hot-reload aur optimized production bundling (750ms build time)."),
        ("Recharts Visuals", "Interactive multi-axis financial charts, Candlesticks, Equity Curves aur Pie charts."),
        ("Modern Glassmorphic UI", "Tailored dark-mode UI with Lucide icons, responsive sidebar aur dynamic metric cards.")
    ],
    CYAN
)

add_card(
    slide3, Inches(4.8), Inches(1.8), Inches(3.7), Inches(5.1),
    "Core API & Business Logic",
    [
        ("FastAPI (Python 3.11+)", "High-performance asynchronous REST API with Swagger UI documentation."),
        ("Pydantic Schemas", "Strict input validation, error handling, aur automatic schema serialization."),
        ("SQLAlchemy 2.0 ORM", "Database abstraction for Models, Forecasts, Backtests, and Stock metadata."),
        ("SQLite / PostgreSQL", "Local lightweight persistence with seamless migration support for cloud Postgres.")
    ],
    PURPLE
)

add_card(
    slide3, Inches(8.8), Inches(1.8), Inches(3.7), Inches(5.1),
    "AI, ML & Quant Pipeline",
    [
        ("yfinance Data Pipeline", "Live & historical OHLCV market quotes with auto-caching and date adjustments."),
        ("Multi-Model ML Engine", "Scikit-Learn (Ridge, Random Forest), XGBoost, aur PyTorch (LSTM/GRU Networks)."),
        ("Pure-NumPy Fallback", "StandardScaler, Ridge, aur Decision Forests bina kisi external heavy package ke kaam karte hain."),
        ("SHAP & FinBERT NLP", "Game-theoretic feature explainability aur contextual financial sentiment scoring.")
    ],
    GREEN
)

# ==============================================================================
# SLIDE 4: FEATURE 1 - INTERACTIVE STOCK DASHBOARD
# ==============================================================================
slide4 = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_background(slide4)
add_header(slide4, "CORE FEATURE 01", "Interactive Stock Market Dashboard", "Real-Time Market Tracking, Dynamic Charts & Essential Stock KPI Cards")

add_card(
    slide4, Inches(0.8), Inches(1.8), Inches(5.6), Inches(5.1),
    "Yeh Feature Kya Karta Hai? (Functionality)",
    [
        ("Live Stock Overview", "User kisi bhi stock ka ticker search ya select kar sakta hai (e.g. AAPL, NVDA, TSLA, RELIANCE.NS, TCS.NS)."),
        ("Interactive Multi-Timeframe Charts", "1M, 3M, 6M, 1Y, 5Y time horizons me stock ka historical price movement display hota hai."),
        ("Candlestick & Line Chart Toggle", "Trader apni preference ke according Line chart ya detailed Open-High-Low-Close (OHLC) Candlestick chart dekh sakta hai."),
        ("Live Financial KPI Cards", "Current Price, Daily Change ($ aur %), Trading Volume, 52-Week High, aur 52-Week Low ek nazar me milte hain."),
        ("Quick-Access Watchlist", "Popular US aur Indian stocks ki curated watchlist jisse single click par instant switch kiya ja sakta hai.")
    ],
    CYAN
)

add_card(
    slide4, Inches(6.8), Inches(1.8), Inches(5.7), Inches(5.1),
    "Kaise Kaam Karta Hai? (Under the Hood)",
    [
        ("Backend yfinance Integration", "FastAPI endpoint `/api/stocks/{symbol}/prices` live data fetch karta hai aur backend SQLite cache me sync karta hai."),
        ("Data Sanitization", "Missing dates, stock splits aur dividend adjustments automatically handle hote hain."),
        ("Auto-Seeding Mechanism", "Server start hote hi essential stocks ka data seed ho jata hai taaki first-load par charts blank na dikhein."),
        ("Resilient Frontend Rendering", "Agar indicators load ho rahe hon, tab bhi Recharts basic price chart turant render kar deta hai bina kisi flicker ke."),
        ("Trader Benefit", "Ek hi screen par bina kisi paid software (jaise TradingView Pro) ke instant professional market overview milta hai.")
    ],
    GREEN
)

# ==============================================================================
# SLIDE 5: FEATURE 2 - ADVANCED TECHNICAL INDICATORS
# ==============================================================================
slide5 = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_background(slide5)
add_header(slide5, "CORE FEATURE 02", "Advanced Technical Indicators Engine", "Mathematical Market Momentum, Trend Analysis & Volatility Calculations")

add_card(
    slide5, Inches(0.8), Inches(1.8), Inches(5.6), Inches(5.1),
    "Supported Technical Indicators",
    [
        ("Simple Moving Averages (SMA 20 & SMA 50)", "Short-term aur medium-term trend identification. Golden Cross / Death Cross signals identify karne ke liye."),
        ("Exponential Moving Average (EMA 20)", "Recent price data ko zyada weight deta hai, jisse rapid trend reversals jaldi catch hote hain."),
        ("Relative Strength Index (RSI 14)", "Momentum oscillator (0-100). Value > 70 means Overbought (Sell signal), Value < 30 means Oversold (Buy signal)."),
        ("MACD (Moving Average Convergence Divergence)", "MACD line (12-26 EMA) aur Signal line (9 EMA) ka difference jo momentum shifts batata hai."),
        ("Bollinger Bands (20, 2 std)", "Upper aur Lower volatility bands jo price extremes aur potential breakout zones indicate karte hain."),
        ("Average True Range (ATR)", "Market volatility aur stop-loss calculation ke liye key volatility metric.")
    ],
    PURPLE
)

add_card(
    slide5, Inches(6.8), Inches(1.8), Inches(5.7), Inches(5.1),
    "Kaise Calculate Hota Hai? (Technical Logic)",
    [
        ("Vectorized Pandas Operations", "Sabhi indicators pure vectorized formulas par calculate hote hain in `backend/app/ml/features.py`, ensuring sub-millisecond execution."),
        ("Edge Case Handling", "Continuous upward rally me zero-loss division issue handle kiya gaya hai taaki RSI NaN na bane (returns 100.0)."),
        ("Rolling Window Warmup", "Short timeframes me bhi indicators crash na hon, isliye backend 365-day historical warmup buffer maintain karta hai."),
        ("Overlay Controls in UI", "User chart par kisi bhi indicator ko on/off toggle kar sakta hai (e.g. SMA lines overlay or RSI sub-panel)."),
        ("Trader Benefit", "Algorithmic confirmation milta hai ki market uptrend me hai, sideways consolidate ho raha hai, ya reversal par hai.")
    ],
    AMBER
)

# ==============================================================================
# SLIDE 6: FEATURE 3 - AI & MACHINE LEARNING FORECAST ENGINE
# ==============================================================================
slide6 = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_background(slide6)
add_header(slide6, "CORE FEATURE 03", "AI Forecast Engine: Machine Learning Models", "Multiple Regression & Deep Learning Algorithms For Price Trend Prediction")

add_card(
    slide6, Inches(0.8), Inches(1.8), Inches(5.6), Inches(5.1),
    "Supported ML Models & Architectures",
    [
        ("Ridge Regression (L2 Regularization)", "Linear baseline model jo feature multicollinearity ko regularize karke stable baseline forecast deta hai."),
        ("Random Forest Regressor", "Ensemble of 100 decision trees jo non-linear market patterns aur complex feature interactions capture karta hai."),
        ("XGBoost Regressor", "Extreme Gradient Boosting jo residuals ko sequentially optimize karke maximum predictive accuracy achieve karta hai."),
        ("LSTM Neural Network (PyTorch)", "Deep Learning Recurrent Neural Network jo sequential time-series memory retain karke long-term trends model karta hai."),
        ("Zero-Dependency Pure-NumPy Fallback", "Cloud/Vercel serverless environments me bina scikit-learn ke bhi Ridge aur Forest models natively train ho sakte hain.")
    ],
    CYAN
)

add_card(
    slide6, Inches(6.8), Inches(1.8), Inches(5.7), Inches(5.1),
    "Training & Evaluation Workflow",
    [
        ("Automated Feature Engineering", "Lagged close prices (1, 2, 5 days), Rolling Returns, RSI, MACD, Volume changes sabhi auto-generate hote hain."),
        ("Standardization & Scaling", "Z-score normalization ensure karta hai ki high-priced stocks aur volume indicators equal priority par learn hon."),
        ("Real-Time Accuracy Metrics", "Model train hote hi system key metrics calculate karta hai: RMSE (Root Mean Squared Error), MAE (Mean Absolute Error), R² Score, aur Directional Accuracy %."),
        ("Dynamic Training UI", "User frontend se koi bhi model, symbol, aur test split select karke 'Train Model' click karta hai aur progress live monitor hoti hai."),
        ("Trader Benefit", "Gut feeling ke bajaye mathematical machine learning models se future price estimation milta hai.")
    ],
    GREEN
)

# ==============================================================================
# SLIDE 7: FEATURE 4 - AUTOREGRESSIVE MULTI-HORIZON PROJECTION
# ==============================================================================
slide7 = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_background(slide7)
add_header(slide7, "CORE FEATURE 04", "Autoregressive Multi-Horizon Forecasting", "1 to 30 Days Ahead Price Projections with Dynamic Confidence Intervals")

add_card(
    slide7, Inches(0.8), Inches(1.8), Inches(5.6), Inches(5.1),
    "Flat Lines vs Autoregressive Curves",
    [
        ("Purana Issue (Traditional Mistake)", "Standard ML models sirf agle 1 din ka forecast karte the, aur 7-day ya 30-day forecast me wahi same number repeat karke flat line bana dete the."),
        ("Hamara Autoregressive Engine", "Har projected day ke output ko next step ke input features (Lag 1, Moving Averages) me feed kiya jata hai."),
        ("Realistic Future Trajectory", "Isse agle 7, 14, ya 30 din ka forecast ek realistic curved trend line banata hai jo market volatility ko simulate karta hai."),
        ("Multiple Forecast Horizons", "User 1 Day (Day trading), 7 Days (Swing trading), 14 Days, ya 30 Days (Monthly outlook) choose kar sakta hai."),
        ("Confidence Bands (Upper & Lower Bounds)", "Model variance ke basis par dynamic upper aur lower confidence bands calculate hoti hain.")
    ],
    PURPLE
)

add_card(
    slide7, Inches(6.8), Inches(1.8), Inches(5.7), Inches(5.1),
    "Kaise Kaam Karta Hai? (Step-by-Step Logic)",
    [
        ("Step 1: Latest Feature Vector", "Backend stock ke last 20 trading days ka data lekar latest feature row build karta hai."),
        ("Step 2: Step-by-Step Prediction", "Model agle din (Day t+1) ka price predict karta hai."),
        ("Step 3: Synthetic Feature Update", "Day t+1 ki predicted price se naye lags (Lag 1, Lag 2) aur technical momentum re-compute hote hain."),
        ("Step 4: Iterative Loop", "Ye process user ke selected horizon (e.g. 30 days) tak loop me run hoti hai."),
        ("Step 5: Visual Projection Chart", "Frontend chart historical price line ke aage dotted neon prediction line aur shaded confidence interval render karta hai."),
        ("Trader Benefit", "Traders ko aane wale dino ka expected price direction aur target levels visually clearly dikhte hain.")
    ],
    AMBER
)

# ==============================================================================
# SLIDE 8: FEATURE 5 - EXPLAINABLE AI (XAI) & SHAP
# ==============================================================================
slide8 = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_background(slide8)
add_header(slide8, "CORE FEATURE 05", "Model Explainability (Explainable AI - XAI)", "Eliminating The Black-Box: Understanding WHY The AI Made A Prediction")

add_card(
    slide8, Inches(0.8), Inches(1.8), Inches(5.6), Inches(5.1),
    "Black Box Problem & SHAP Framework",
    [
        ("The 'Black Box' AI Dilemma", "Traditional AI systems sirf prediction dete hain (e.g. 'NVDA will go up 4%'), lekin ye explain nahi karte ki ye prediction kyu aayi."),
        ("Finance Me Explainability Zaroori Hai", "Institutional traders aur investors bina rationale samjhe AI par trust nahi kar sakte."),
        ("SHAP (SHapley Additive exPlanations)", "Game Theory (Cooperative Game Theory) based mathematical framework jo har input feature ka exact contribution calculate karta hai."),
        ("Top Feature Drivers", "System rank karta hai ki kaun se factors ne prediction ko sabse zyada influence kiya (e.g. RSI_14, SMA_20, 5-Day Lag, Volatility).")
    ],
    ROSE
)

add_card(
    slide8, Inches(6.8), Inches(1.8), Inches(5.7), Inches(5.1),
    "Kaise Kaam Karta Hai? (Under the Hood)",
    [
        ("TreeExplainer & KernelExplainer", "Tree-based models (Random Forest, XGBoost) ke liye SHAP TreeExplainer use hota hai jo exact Shapley values compute karta hai."),
        ("Feature Importance Ranking", "Positive contributions (jo price ko upar push kar rahe hain) aur Negative contributions (jo price ko suppress kar rahe hain) clearly separate hote hain."),
        ("Visual Waterfall & Summary Bar Chart", "Frontend Explainability Page par interactive horizontal bar charts render hote hain jo feature dominance dikhate hain."),
        ("Pure-NumPy Feature Attribution Fallback", "Agar SHAP library missing ho, toh system internal tree split impurity reduction se feature weights calculate karta hai."),
        ("Trader Benefit", "Trader ko pata chalta hai ki AI ka bullish signal RSI oversold hone ki wajah se hai ya moving average breakout ki wajah se.")
    ],
    CYAN
)

# ==============================================================================
# SLIDE 9: FEATURE 6 - LIVE FINANCIAL NEWS SENTIMENT ANALYSIS
# ==============================================================================
slide9 = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_background(slide9)
add_header(slide9, "CORE FEATURE 06", "Live Financial News Sentiment Engine", "Free Live News Scraping, FinBERT NLP Scoring & Historical Sentiment Trends")

add_card(
    slide9, Inches(0.8), Inches(1.8), Inches(5.6), Inches(5.1),
    "Live News Engine & NLP Scoring",
    [
        ("100% Free Live News Scraping", "Paid News API keys ki dependency khatam. Backend Yahoo Finance Search API aur Google News RSS feeds se real-time news fetch karta hai."),
        ("Multi-Market Coverage", "US Tickers (AAPL, NVDA, TSLA) aur Indian NSE Tickers (RELIANCE.NS, TCS.NS) dono ke exact live articles aate hain."),
        ("FinBERT & VADER Sentiment Scoring", "Har headline ko process karke compound score nikalta hai: Score range -1.0 (Extreme Bearish) se lekar +1.0 (Extreme Bullish)."),
        ("Live Sentiment Distribution", "Articles ko Positive, Neutral, aur Negative categories me classify karke dynamic percentage pie chart generate hota hai."),
        ("Multi-Day Historical Trend", "Articles ko dates ke basis par group karke daily sentiment curve banti hai jo price movement ke saath correlate karti hai.")
    ],
    GREEN
)

add_card(
    slide9, Inches(6.8), Inches(1.8), Inches(5.7), Inches(5.1),
    "Kaise Kaam Karta Hai? (Pipeline Architecture)",
    [
        ("Step 1: Real-Time RSS/API Query", "User jaise hi stock select karta hai, `backend/app/sentiment/analyzer.py` live news scrape karta hai."),
        ("Step 2: Lexicon & Transformer Scoring", "VADER financial lexicon aur FinBERT models context-aware scoring karte hain (e.g. 'Earnings beat expectations' = +0.85)."),
        ("Step 3: Database Aggregation", "Har date ka average score `SentimentScore` database table me record hota hai."),
        ("Step 4: Dynamic Frontend Sync", "Sentiment Page par real-time pie chart aur headline cards render hote hain with direct source links aur timestamps."),
        ("Trader Benefit", "Earnings release ya major corporate events ke waqt market sentiment ka exact numerical score milta hai.")
    ],
    CYAN
)

# ==============================================================================
# SLIDE 10: FEATURE 7 - QUANTITATIVE ALGORITHMIC BACKTESTING
# ==============================================================================
slide10 = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_background(slide10)
add_header(slide10, "CORE FEATURE 07", "Quantitative Algorithmic Backtesting Engine", "Test Trading Strategies on Historical Data Before Risking Real Capital")

add_card(
    slide10, Inches(0.8), Inches(1.8), Inches(5.6), Inches(5.1),
    "Built-In Trading Strategies",
    [
        ("Moving Average Crossover (SMA 20/50)", "Trend-following strategy: Buy jab short-term SMA long-term SMA ko upar cross kare; Sell jab niche cross kare."),
        ("RSI Mean Reversion (14)", "Counter-trend strategy: Buy jab RSI < 30 (Oversold bounce expected); Sell jab RSI > 70 (Overbought exhaustion)."),
        ("MACD Momentum Strategy", "Fast MACD line crossover across Signal line with zero-line confirmation."),
        ("AI ML Prediction Strategy", "AI model ke next-day forecast ke basis par automatic Buy/Sell signals trigger hote hain."),
        ("Customizable Simulation Parameters", "Starting Capital (e.g. $10,000), Commission fee (0.1%), Slippage modeling, aur Date range adjust karne ki suvidha.")
    ],
    PURPLE
)

add_card(
    slide10, Inches(6.8), Inches(1.8), Inches(5.7), Inches(5.1),
    "Kaise Kaam Karta Hai? (Simulation Engine)",
    [
        ("High-Speed Vectorized Simulation", "Purana engine har step par technical indicators rebuild karta tha (~25s). Naya optimized engine pre-computes indicators once and finishes in < 1.5 seconds!"),
        ("Trade Lifecycle Management", "Position Entry, Stop Loss, Take Profit, Cash Balance, aur Portfolio Valuation har bar par accurate update hote hain."),
        ("Equity Curve vs Buy & Hold", "System strategy ki equity curve ko Buy-and-Hold benchmark ke saath compare karta hai."),
        ("Complete Trade Log", "Har single executed trade ki Entry Date, Exit Date, Entry Price, Exit Price, Shares, P&L ($), aur P&L (%) table me aati hai."),
        ("Trader Benefit", "Trader bina 1 rupee risk kiye mathematical proof dekh sakta hai ki uski strategy profitable hai ya nahi.")
    ],
    GREEN
)

# ==============================================================================
# SLIDE 11: FEATURE 8 - RISK MANAGEMENT & FINANCIAL ANALYTICS
# ==============================================================================
slide11 = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_background(slide11)
add_header(slide11, "QUANTITATIVE METRICS", "Risk Management & Advanced Financial Analytics", "Institutional-Grade Risk Measurement Beyond Simple P&L")

add_card(
    slide11, Inches(0.8), Inches(1.8), Inches(3.7), Inches(5.1),
    "Return & Profitability",
    [
        ("Total Return (%)", "Initial capital par total percentage profit ya loss across the testing period."),
        ("Benchmark Return (%)", "Usi period me simple stock hold karne par kya return milta."),
        ("CAGR (Compound Annual Growth)", "Year-over-year geometric progression growth rate."),
        ("Alpha (Strategy Outperformance)", "Benchmark market return ke comparison me strategy ne kitna excess profit generate kiya.")
    ],
    CYAN
)

add_card(
    slide11, Inches(4.8), Inches(1.8), Inches(3.7), Inches(5.1),
    "Risk-Adjusted Ratios",
    [
        ("Sharpe Ratio (Annualized)", "Excess return per unit of total risk (Volatility). Ratio > 1.0 means good, > 2.0 means exceptional risk-adjusted performance."),
        ("Sortino Ratio", "Sirf Downside (Negative) volatility ko penalize karta hai, upside swings ko nahi."),
        ("Profit Factor", "Gross Profits / Gross Losses ka ratio. Value > 1.5 indicates strong edge.")
    ],
    AMBER
)

add_card(
    slide11, Inches(8.8), Inches(1.8), Inches(3.7), Inches(5.1),
    "Capital Preservation & Stats",
    [
        ("Maximum Drawdown (MDD %)", "Peak capital se trough tak ka sabse bada drop. Capital risk measure karne ka sabse important metric."),
        ("Win Rate (%)", "Total profitable trades vs total executed trades ka percentage ratio."),
        ("Average Win / Loss Ratio", "Winning trades ka average profit vs losing trades ka average loss."),
        ("Trade Count", "Overfitting aur statistical significance verify karne ke liye total trade sample size.")
    ],
    ROSE
)

# ==============================================================================
# SLIDE 12: FEATURE 9 - MODEL REGISTRY & LIFECYCLE MANAGEMENT
# ==============================================================================
slide12 = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_background(slide12)
add_header(slide12, "MLOPS & GOVERNANCE", "Model Registry & Performance Benchmarking", "Track, Compare, Version & Deploy The Best Performing Models")

add_card(
    slide12, Inches(0.8), Inches(1.8), Inches(5.6), Inches(5.1),
    "Model Registry Capabilities",
    [
        ("Artifact Versioning", "Har trained model (Ridge, Random Forest, XGBoost, LSTM) artifact metadata ke saath save hota hai."),
        ("Hyperparameter Logging", "Training parameters (e.g. n_estimators, learning_rate, lookback_window, test_split) automatically record hote hain."),
        ("Performance Leaderboard", "Sabhi models ka side-by-side comparison table: RMSE, MAE, R² score, aur Directional Accuracy."),
        ("Active Model Selector", "Dashboard aur Forecast pages ke liye best-performing model ko single click me active select kiya ja sakta hai."),
        ("Model Deletion & Cleanup", "Outdated ya underperforming models ko clean karne ke liye safe delete controls.")
    ],
    PURPLE
)

add_card(
    slide12, Inches(6.8), Inches(1.8), Inches(5.7), Inches(5.1),
    "Enterprise MLOps Significance",
    [
        ("Continuous Re-Training", "Naye market data aane par models ko quickly re-train karke updated metrics compare kiye ja sakte hain."),
        ("Data Drift Detection", "Agar market regime change ho jaye (e.g. Bull market to Bear market), toh purane model ki dropping accuracy leaderboard par dikh jati hai."),
        ("Automated Fallback Architecture", "Agar complex PyTorch LSTM model serverless environment me unavailable ho, toh registry auto-fallback model serve karti hai."),
        ("Clean Separation of Concerns", "Models, Features, aur Business logic alag modules me segregated hain for scalability."),
        ("Developer & User Value", "Complete machine learning lifecycle platform ke andar hi manage hota hai bina kisi external MLOps SaaS tool ke.")
    ],
    CYAN
)

# ==============================================================================
# SLIDE 13: DEPLOYMENT & DEVOPS ARCHITECTURE
# ==============================================================================
slide13 = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_background(slide13)
add_header(slide13, "DEPLOYMENT & INFRASTRUCTURE", "DevOps & Cloud Deployment Architecture", "From Local Development to Worldwide Public Access in Seconds")

add_card(
    slide13, Inches(0.8), Inches(1.8), Inches(3.7), Inches(5.1),
    "1. Local Development",
    [
        ("FastAPI Development Server", "Uvicorn ASGI server running on `http://127.0.0.1:8000` with hot-reload."),
        ("Vite Frontend Server", "Blazing-fast client dev server running on `http://localhost:5173`."),
        ("Local SQLite Database", "Zero-configuration file-based database with automatic folder & table creation."),
        ("Full Pytest Suite", "39 automated unit & integration tests covering APIs, ML training, indicators, and sentiment.")
    ],
    CYAN
)

add_card(
    slide13, Inches(4.8), Inches(1.8), Inches(3.7), Inches(5.1),
    "2. Cloudflare HTTPS Tunnel",
    [
        ("One-Click Batch Launcher", "`START_ONLINE_BACKEND.bat` script local machine ko internet se connect karta hai."),
        ("Free Public HTTPS Domain", "Cloudflare secure tunnel through `*.trycloudflare.com` URL generate hota hai."),
        ("Auto-Clipboard Copy", "Live public URL directly system clipboard par copy ho jata hai for instant Vercel setup."),
        ("Live Traffic Monitoring", "Incoming API calls terminal window par live visual streaming me display hote hain.")
    ],
    AMBER
)

add_card(
    slide13, Inches(8.8), Inches(1.8), Inches(3.7), Inches(5.1),
    "3. Cloud & Docker",
    [
        ("Vercel Frontend Hosting", "Frontend Vite build Vercel global CDN par deploy hota hai for sub-second latency worldwide."),
        ("Docker Containerization", "`Dockerfile` with Python 3.11-slim for consistent multi-platform deployments."),
        ("Hugging Face Spaces Support", "`deploy-to-hf.ps1` script allows 1-command 24/7 free Docker hosting on Hugging Face."),
        ("Cross-Origin Security (CORS)", "Configurable CORS origins so production web apps can communicate securely.")
    ],
    GREEN
)

# ==============================================================================
# SLIDE 14: FUTURE ROADMAP & CONCLUSION
# ==============================================================================
slide14 = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_background(slide14)
add_header(slide14, "FUTURE ROADMAP & CONCLUSION", "Future Enhancements & Project Summary", "The Next Evolution of AI-Driven Quantitative Trading")

add_card(
    slide14, Inches(0.8), Inches(1.8), Inches(5.6), Inches(5.1),
    "Future Enhancements (Upcoming Features)",
    [
        ("Live Broker API Integration", "Zerodha Kite Connect, Angel One, aur Alpaca API ke through automated paper trading aur live execution."),
        ("Multi-Asset Portfolio Optimization", "Markowitz Efficient Frontier aur Modern Portfolio Theory (MPT) ke through optimal capital allocation."),
        ("Transformer-Based Time-Series (PatchTST)", "State-of-the-art PatchTST aur Informer models for long-sequence market forecasting."),
        ("Real-Time Telegram & Discord Alerts", "Jab bhi AI high-confidence bullish breakout ya overbought reversal detect kare, instant phone notification."),
        ("Alternative Data Feeds", "Reddit r/wallstreetbets, Twitter/X sentiment aur SEC Form-4 insider buying/selling analysis.")
    ],
    PURPLE
)

add_card(
    slide14, Inches(6.8), Inches(1.8), Inches(5.7), Inches(5.1),
    "Project Conclusion (Summary)",
    [
        ("Complete End-to-End Solution", "Data ingestion se lekar machine learning, explainability, news sentiment, aur strategy backtesting tak sab ek jagah consolidated hai."),
        ("Solves Real-World Problems", "Retail traders ko institutional-grade quant analytics aur transparent AI guidance provide karta hai."),
        ("High Reliability & Robustness", "Pure-NumPy ML fallback, free live scraping, 39 passed unit tests aur optimized <1.5s backtester."),
        ("Clean, Production-Ready Codebase", "Modular FastAPI backend, modern React TypeScript frontend, aur comprehensive documentation."),
        ("Questions & Discussion", "Thank you! Open for questions, code walkthrough, and live demonstration.")
    ],
    GREEN
)

# Save Presentation
output_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "AI_Stock_Market_Platform_Presentation.pptx")
prs.save(output_path)
print(f"Presentation successfully created at: {output_path}")
