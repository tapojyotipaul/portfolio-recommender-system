# Quick Start Guide 🚀

Get the Portfolio Intelligence System up and running in 5 minutes.

## Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

## Installation & Setup

### Step 1: Create Virtual Environment
```bash
# Create virtual environment
python -m venv venv

# Activate it
# On Windows:
venv\Scripts\activate

# On macOS/Linux:
source venv/bin/activate
```

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 3: (Optional) Configure API Key
```bash
# Copy the example environment file
cp .env.example .env

# Edit .env and add your OpenAI API key
# OPENAI_API_KEY=sk-your-key-here
```

## Running the App

```bash
streamlit run app.py
```

The app will automatically open in your browser at `http://localhost:8501`

---

## App Navigation

### 🏠 **Home Dashboard**
- **Portfolio Overview**: Total value, holdings, sector allocation
- **Market Status**: Current rates, inflation, market trend
- **Quick Actions**: Navigate to analysis, recommendations, or settings
- **Holdings Table**: Detailed breakdown of all positions

### 🔍 **Analysis**
- **Select Agents**: Choose which analyses to run
- **Run Analysis**: Execute all agents or specific ones
- **View Reports**: Get detailed insights from each agent
- **Agents Included**:
  - 📈 Analysis Agent - Portfolio holdings analysis
  - 🌍 Market Agent - Economic conditions & trends
  - 📥 Ingestion Agent - Data fetching & validation
  - 💡 Recommendation Agent - Action items

### 💡 **Recommendations**
- **Risk Profile Selection**: Choose Conservative, Moderate, or Aggressive
- **AI Recommendations**: Get personalized portfolio actions
- **Action Items Table**: Prioritized buy/sell/hold recommendations
- **Risk Comparison**: Before/after portfolio risk metrics

### ⚙️ **Settings**
- **Rebalancing**: Set frequency (Monthly, Quarterly, etc.)
- **Risk Tolerance**: Adjust your risk appetite
- **Notifications**: Enable/disable alerts
- **Export**: Download portfolio reports

---

## Example Workflow

1. **Start**: Click "Home" to see your portfolio
2. **Analyze**: Click "🔍 Run Full Analysis" to see agent insights
3. **Recommend**: Click "💡 Get Recommendations"
4. **Select Profile**: Choose your risk tolerance (Conservative/Moderate/Aggressive)
5. **Review**: Check the AI-generated action items
6. **Adjust**: Use Settings to customize preferences

---

## What's Included

```
portfolio-recommender-system/
├── app.py              # Main Streamlit application (500+ lines)
├── config.py           # Configuration & mock data
├── utils.py            # Agent logic & utilities
├── requirements.txt    # Dependencies
├── README.md           # Full documentation
├── QUICKSTART.md       # This file
├── .env.example        # Environment template
├── .gitignore          # Git exclusions
└── .streamlit/
    └── config.toml     # Streamlit configuration
```

---

## Mock Data

The system comes pre-loaded with sample data:

### Portfolio Holdings
- **AAPL** - 50 shares @ $189.95
- **MSFT** - 30 shares @ $370.48
- **JPM** - 25 shares @ $171.05
- **JNJ** - 40 shares @ $155.92
- **PG** - 35 shares @ $161.50
- **XOM** - 20 shares @ $113.26
- **AMZN** - 15 shares @ $174.12
- **GLD** - 100 shares @ $192.34

**Total Portfolio Value**: ~$500K
**Sectors**: Technology, Finance, Healthcare, Consumer Staples, Energy, Commodities

### Market Conditions
- Interest Rate: 5.25%
- Inflation: 3.2%
- Unemployment: 3.8%
- VIX: 18.5

---

## Troubleshooting

### App won't start?
```bash
# Upgrade pip
python -m pip install --upgrade pip

# Reinstall dependencies
pip install -r requirements.txt --upgrade

# Run again
streamlit run app.py
```

### Port 8501 already in use?
```bash
# Run on different port
streamlit run app.py --server.port 8502
```

### Agents not responding?
- Check `config.py` - mock data should be defined
- Verify utilities are imported correctly in `app.py`
- Check console for error messages

### How to integrate real API?
- Get OpenAI API key from https://platform.openai.com
- Add to `.env` file: `OPENAI_API_KEY=sk-your-key`
- Modify agent functions in `utils.py` to call real API
- See README.md for integration examples

---

## Key Features Explained

### 📊 Portfolio Analysis
- **Sector Allocation**: Shows how portfolio is distributed
- **Concentration Risk**: Identifies over-weighted sectors
- **Diversification**: Suggests balance improvements

### 🤖 AI Agents
Each agent specializes in different analysis:

| Agent | Function |
|-------|----------|
| Analysis | Holdings, risks, concentration |
| Market | Economics, trends, outlook |
| Ingestion | Data freshness, ratings |
| Recommendation | Actions, rationale, priorities |

### 💰 Recommendations
Generated based on:
- Current holdings and allocation
- Market conditions and outlook
- Selected risk profile
- Rating changes and analyst views

### ⚖️ Risk Profiles
- **Conservative**: 40% stocks, 40% bonds, 20% cash
- **Moderate**: 60% stocks, 30% bonds, 10% cash
- **Aggressive**: 80% stocks, 15% bonds, 5% cash

---

## Next Steps

### To Customize
1. Edit `config.py` to change mock portfolio data
2. Modify `app.py` to adjust UI layout
3. Update `utils.py` to change analysis logic

### To Integrate Real Data
1. Add yfinance: `pip install yfinance`
2. Replace mock prices with real API calls
3. Connect to market data providers

### To Add Real AI
1. Get OpenAI API key from platform.openai.com
2. Update `.env` with your key
3. Modify agent functions to use real API
4. See README.md for code examples

### To Deploy
1. GitHub - Push code to repository
2. Streamlit Cloud - Connect and deploy automatically
3. Docker - Build and run containerized version
4. VPS - Deploy to any cloud provider

---

## Performance Tips

- **Caching**: Results are cached for 1 minute by default
- **Lazy Loading**: Data loads only when needed
- **Batch Operations**: Agents can run in parallel

---

## Getting Help

- **README.md**: Full documentation and API guides
- **Issues**: Check troubleshooting section
- **GitHub**: Create issue for bugs/features
- **Email**: paultapojyoti497@gmail.com

---

## Common Modifications

### Change Portfolio Holdings
Edit `config.py`:
```python
MOCK_HOLDINGS = {
    "AAPL": {"qty": 50, "price": 189.95, "sector": "Technology"},
    # Add or modify holdings
}
```

### Adjust Market Conditions
```python
MOCK_MARKET_CONDITIONS = {
    "interest_rate": 5.25,  # Change this value
    "inflation_rate": 3.2,
    # ...
}
```

### Modify Recommendations
Edit the `generate_recommendations()` function in `utils.py`

---

## Summary

You now have a fully functional Portfolio Intelligence System! 🎉

```bash
# The essential commands:
python -m venv venv          # Setup
venv\Scripts\activate        # Activate
pip install -r requirements.txt  # Install
streamlit run app.py         # Run
```

Open `http://localhost:8501` and start analyzing portfolios!

---

**Happy investing! 📈**
