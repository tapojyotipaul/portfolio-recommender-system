# Portfolio Intelligence System 📊

An AI-powered multi-agent portfolio recommendation system built with OpenAI SDK, Streamlit, and modern Python. This system analyzes investment portfolios, market conditions, and generates actionable recommendations using coordinated AI agents.

> 📚 **Documentation set**: This file covers features and usage. For deeper dives see
> [ARCHITECTURE.md](ARCHITECTURE.md) (module design & patterns),
> [AGENTS.md](AGENTS.md) (agent internals & extension),
> [SETUP_AND_RUN.md](SETUP_AND_RUN.md) (install/verify/deploy),
> [QUICKSTART.md](QUICKSTART.md) (5-minute walkthrough).

## 🌟 Features

### Core Functionality
- **Multi-Agent Architecture**: Four specialized AI agents working in coordination
- **Portfolio Analysis**: Deep analysis of holdings, sector allocation, and risk exposure
- **Market Intelligence**: Real-time market conditions and trend analysis
- **Smart Recommendations**: AI-generated, data-driven portfolio recommendations
- **Risk Assessment**: Comprehensive risk profiling and portfolio optimization
- **Interactive Dashboard**: Streamlit-based user interface for end-to-end workflow

### Key Agents

#### 1. **Analysis Agent** 📈
- Analyzes current portfolio holdings and composition
- Evaluates sector concentration and diversification
- Performs risk assessment on existing positions
- Identifies portfolio imbalances and opportunities

#### 2. **Market Analysis Agent** 🌍
- Monitors macro-economic indicators (interest rates, inflation, unemployment)
- Analyzes market trends and sentiment
- Evaluates sector performance
- Interprets Fed policy and market sentiment

#### 3. **Data Ingestion Agent** 📥
- Fetches and validates portfolio data
- Tracks rating changes and analyst upgrades/downgrades
- Consolidates data from multiple sources
- Ensures data freshness and accuracy

#### 4. **Recommendation Agent** 💡
- Generates actionable buy/sell/hold recommendations
- Provides clear rationale for each recommendation
- Considers risk-return trade-offs
- Suggests rebalancing strategies

---

## 🏗️ Architecture

```
portfolio-recommender-system/
├── app.py                       # Streamlit entry point (router only)
├── src/
│   ├── config/                  # Settings, constants, mock data
│   ├── models/                  # Type-safe dataclasses (Portfolio, Market, Recommendation)
│   ├── agents/                  # BaseAgent + 4 specialized agents
│   ├── services/                # Business logic (PortfolioService, MarketService)
│   ├── ui/pages/                # One module per Streamlit page
│   ├── utils/                   # Logger, cache, helpers
│   └── orchestrator.py          # Agent coordination (parallel execution)
├── tests/                       # pytest unit tests
├── requirements.txt             # Python dependencies
└── README.md                    # This file
```

See [ARCHITECTURE.md](ARCHITECTURE.md) for the full module breakdown and design patterns used.

### Data Flow

```
User Input
    ↓
Portfolio Dashboard
    ↓
Multi-Agent Analysis Pipeline
    ├─→ Analysis Agent (Holdings Analysis)
    ├─→ Market Agent (Economic Conditions)
    ├─→ Ingestion Agent (Data Fetching)
    └─→ Recommendation Agent (Action Items)
    ↓
Recommendations & Insights
    ↓
Portfolio Adjustments
```

---

## 🚀 Getting Started

### Prerequisites
- Python 3.8+
- pip or conda for package management
- OpenAI API key (for production use)

### Installation

1. **Clone the repository**
   ```bash
   cd portfolio-recommender-system
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables** (Optional for production)
   ```bash
   cp .env.example .env
   # Edit .env and add your OpenAI API key
   export OPENAI_API_KEY="your-api-key-here"
   ```

### Running the Application

```bash
streamlit run app.py
```

The application will open in your browser at `http://localhost:8501`

---

## 📖 User Guide

### 1. **Home Dashboard**
   - View portfolio overview and key metrics
   - See current holdings and sector allocation
   - Monitor market conditions in real-time
   - Access quick navigation to analysis and recommendations

### 2. **Portfolio Analysis**
   - **Run Full Analysis**: Execute all four agents simultaneously
   - **Select Specific Agents**: Choose which analyses to run
   - **View Detailed Reports**: Get comprehensive insights for each agent's analysis
   - **Export Results**: Save analysis reports for future reference

### 3. **Recommendations**
   - **Select Risk Profile**: Choose Conservative, Moderate, or Aggressive
   - **Generate AI Recommendations**: Get personalized action items
   - **View Action Items**: See prioritized buy/sell/hold recommendations
   - **Risk Assessment**: Compare current vs. recommended portfolio risk

### 4. **Portfolio Settings**
   - Configure rebalancing frequency
   - Set risk tolerance levels
   - Manage notification preferences
   - Export portfolio reports

---

## 🔧 Configuration

### Mock Data Structure

The system uses mock data for demonstration. Modify `src/config/mock_data.py` to customize:

```python
# Mock Holdings
MOCK_HOLDINGS = {
    "AAPL": {"qty": 50, "price": 189.95, "sector": "Technology"},
    # Add more holdings...
}

# Market Conditions
MOCK_MARKET_CONDITIONS = {
    "interest_rate": 5.25,
    "inflation_rate": 3.2,
    # Add more conditions...
}

# Risk Profiles (src/config/constants.py)
RISK_PROFILE_ALLOCATIONS = {
    RiskProfile.CONSERVATIVE: {"stocks": 40, "bonds": 40, "cash": 20},
    RiskProfile.MODERATE: {"stocks": 60, "bonds": 30, "cash": 10},
    RiskProfile.AGGRESSIVE: {"stocks": 80, "bonds": 15, "cash": 5},
}
```

### Risk Profiles

Three pre-configured risk profiles:

| Profile | Stocks | Bonds | Cash | Use Case |
|---------|--------|-------|------|----------|
| **Conservative** | 40% | 40% | 20% | Retirees, capital preservation |
| **Moderate** | 60% | 30% | 10% | Balanced growth & income |
| **Aggressive** | 80% | 15% | 5% | Long-term growth, high risk tolerance |

---

## 🤖 How the Agents Work

### Agent Communication Flow

1. **User Input Received**
   - Portfolio data and preferences
   - Selected analysis options
   - Risk profile selection

2. **Context Building**
   - Agents receive unified context object
   - Includes portfolio summary, market data, risk profile
   - Each agent specializes in different aspects

3. **Parallel Execution**
   - Agents can run independently or sequentially
   - Each produces specialized analysis
   - Results aggregated for recommendations

4. **Output Generation**
   - Formatted reports for display
   - Actionable recommendations
   - Risk assessments and comparisons

### Mock API Integration

Currently, each agent (`src/agents/*.py`) generates its report from mock portfolio/market
data instead of calling the OpenAI API, so the app runs end-to-end with zero external
dependencies or API keys.

```python
# src/agents/analysis.py
class AnalysisAgent(BaseAgent):
    def execute(self, context: Dict[str, Any]) -> str:
        portfolio: Portfolio = context.get("portfolio")
        return self._generate_report(portfolio)  # mock report, no API call
```

**To integrate real OpenAI API**, replace the `execute()` body in any agent under
`src/agents/` with a real call, e.g.:

```python
from openai import OpenAI
from src.config import settings

client = OpenAI(api_key=settings.OPENAI_API_KEY)

class AnalysisAgent(BaseAgent):
    def execute(self, context: Dict[str, Any]) -> str:
        portfolio = context["portfolio"]
        response = client.chat.completions.create(
            model=settings.MODEL,
            messages=[
                {"role": "system", "content": "You are a portfolio analysis agent..."},
                {"role": "user", "content": json.dumps(portfolio.sector_allocation)},
            ],
            temperature=0.7,
            max_tokens=1500,
        )
        return response.choices[0].message.content
```

---

## 📊 Portfolio Metrics Explained

### Portfolio Overview
- **Total Value**: Sum of all holdings at current prices
- **Number of Holdings**: Total stocks/assets in portfolio
- **Sector Allocation**: Percentage breakdown by sector
- **Largest Position**: Highest value individual holding

### Risk Metrics
- **Beta**: Portfolio volatility relative to market (1.0 = market average)
- **Expected Volatility**: Standard deviation of returns
- **Sharpe Ratio**: Risk-adjusted return metric (higher is better)
- **Max Drawdown**: Largest decline from peak to trough

### Market Indicators
- **Interest Rate**: Fed's benchmark interest rate
- **Inflation Rate**: Year-over-year inflation percentage
- **VIX Index**: Market volatility/fear gauge
- **Sector Performance**: YTD returns by sector

---

## 🔒 Security & Best Practices

### API Key Management
- Never hardcode API keys in source code
- Use environment variables or `.env` files
- Rotate API keys regularly
- Restrict API key permissions in OpenAI console

### Data Privacy
- Mock data uses no real personal information
- In production, implement encryption for sensitive data
- Follow GDPR/CCPA compliance requirements
- Audit API usage and access logs

### Error Handling
- Try-catch blocks for API failures
- Fallback to mock data if API unavailable
- User-friendly error messages
- Logging for debugging

---

## 🧪 Testing & Development

### Testing Agent Responses
Run the pytest suite or exercise an agent directly:

```bash
# Run the full unit test suite
pytest tests/ -v

# Test Analysis Agent directly
python -c "
from src.services import PortfolioService
from src.agents import AnalysisAgent
agent = AnalysisAgent()
print(agent.execute({'portfolio': PortfolioService.load_portfolio()}))
"
```

### Debugging
Enable Streamlit debug mode:
```bash
streamlit run app.py --logger.level=debug
```

### Performance Optimization
- Cache API responses with TTL
- Batch agent calls when possible
- Use streaming for large responses
- Implement request rate limiting

---

## 📈 Sample Workflow

### Scenario: Conservative Investor Seeking Portfolio Optimization

1. **Start**: User navigates to Home dashboard
   - Views current portfolio: $500K across 8 holdings
   - Notes high tech concentration (42%)
   - Observes rising interest rates (5.25%)

2. **Analysis Phase**: Runs Multi-Agent Analysis
   - **Analysis Agent** identifies tech concentration risk
   - **Market Agent** notes rate hike impact on bonds
   - **Ingestion Agent** reports MSFT upgrade to Buy
   - **Recommendation Agent** suggests rebalancing

3. **Recommendation Phase**: Gets Personalized Advice
   - Selects "Conservative" risk profile
   - Receives action items:
     - Reduce AAPL by 15% (take profits)
     - Increase JPM by $12K (rate benefits)
     - Maintain JNJ holdings (stability)

4. **Implementation**: Reviews and Executes
   - Confirms recommended trades
   - Portfolio rebalanced to 35% tech (from 42%)
   - New Sharpe ratio: 1.65 (improved from 1.42)

---

## 🔄 Integration Examples

### Connecting Real Market Data
```python
# src/services/portfolio.py
import yfinance as yf
from src.config import MOCK_HOLDINGS

def fetch_real_prices():
    tickers = list(MOCK_HOLDINGS.keys())
    data = yf.download(tickers, period="1d")
    return data['Close'].iloc[-1].to_dict()
```

### OpenAI API Integration
```python
from openai import OpenAI

def real_agent_analysis(portfolio_data):
    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
    
    prompt = f"""
    Analyze this portfolio: {json.dumps(portfolio_data)}
    Provide specific buy/sell recommendations with clear rationale.
    """
    
    response = client.chat.completions.create(
        model="gpt-4",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.7
    )
    return response.choices[0].message.content
```

### Slack Integration
```python
from slack_sdk import WebClient

def send_recommendation(recommendation):
    client = WebClient(token=os.getenv("SLACK_TOKEN"))
    client.chat_postMessage(
        channel="#portfolio-updates",
        text=f"📊 New Recommendation: {recommendation}"
    )
```

---

## 🚀 Deployment

### Local Deployment
```bash
streamlit run app.py
```

### Streamlit Cloud
1. Push code to GitHub
2. Visit [share.streamlit.io](https://share.streamlit.io)
3. Select repository and branch
4. Set `OPENAI_API_KEY` in secrets

### Docker Deployment
```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

EXPOSE 8501

CMD ["streamlit", "run", "app.py"]
```

Build and run:
```bash
docker build -t portfolio-recommender .
docker run -p 8501:8501 portfolio-recommender
```

---

## 📚 Dependencies

| Package | Version | Purpose |
|---------|---------|---------|
| `streamlit` | 1.28.0 | Web framework |
| `openai` | 1.3.0 | AI agent integration |
| `pandas` | 2.1.1 | Data manipulation |
| `numpy` | 1.26.0 | Numerical computing |
| `python-dotenv` | 1.0.0 | Environment management |
| `pydantic` | 2.4.0 | Data validation |

`requirements.txt` also pins dev tooling (`pytest`, `pytest-cov`, `black`, `flake8`, `mypy`)
used for testing and linting — see [SETUP_AND_RUN.md](SETUP_AND_RUN.md) for the dev workflow.

---

## 🤝 Contributing

Contributions welcome! Areas for enhancement:

- [ ] Real-time market data integration (yfinance, Alpha Vantage)
- [ ] Database integration (PostgreSQL, MongoDB)
- [ ] Advanced ML models for prediction
- [ ] Multi-user authentication
- [ ] Email/SMS notifications
- [ ] Mobile app version
- [ ] Historical performance tracking
- [ ] Portfolio backtesting

---

## 📝 Troubleshooting

### Common Issues

**Issue**: App won't start
```
Solution: pip install -r requirements.txt --upgrade
```

**Issue**: Agents returning empty responses
```
Solution: Check src/config/mock_data.py is properly defined
```

**Issue**: Slow performance
```
Solution: Enable caching in Streamlit
@st.cache_data
def get_portfolio(): ...
```

---

## 📞 Support & Contact

- **Issues**: Create GitHub issue for bugs
- **Questions**: Check documentation first
- **Email**: paultapojyoti497@gmail.com
- **LinkedIn**: Add your profile

---

## 📄 License

This project is licensed under the MIT License - see LICENSE file for details.

---

## 🎓 Learning Resources

- [OpenAI API Documentation](https://platform.openai.com/docs)
- [Streamlit Documentation](https://docs.streamlit.io)
- [Python Best Practices](https://peps.python.org/pep-0008/)
- [Financial Analysis Guide](https://en.wikipedia.org/wiki/Financial_analysis)

---

## 🌐 Roadmap

### v1.0 (Current)
- ✅ Multi-agent analysis framework
- ✅ Portfolio analysis dashboard
- ✅ Mock recommendations engine
- ✅ Risk profile customization

### v1.1 (Planned)
- 🔜 Real OpenAI API integration
- 🔜 Database persistence
- 🔜 User authentication
- 🔜 Performance analytics

### v2.0 (Future)
- 🔜 ML-powered predictions
- 🔜 Multi-portfolio management
- 🔜 Mobile app
- 🔜 Advanced backtesting

---

## 🙌 Acknowledgments

Built with inspiration from:
- Modern portfolio theory (Markowitz, Sharpe)
- Multi-agent AI systems
- Real-world wealth management practices
- Community feedback and contributions

---

**Last Updated**: June 2026
**Maintained By**: Portfolio Intelligence Team

---

## Quick Start Summary

```bash
# 1. Clone and setup
cd portfolio-recommender-system
python -m venv venv
source venv/bin/activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the app
streamlit run app.py

# 4. Open browser
# http://localhost:8501
```

**Ready to optimize your portfolio? Let's get started! 🚀**
