# Multi-Agent Architecture Guide 🤖

Deep dive into the Portfolio Intelligence System's multi-agent architecture and how to extend it.

---

## Architecture Overview

The system uses a coordinator pattern where a central orchestrator manages four specialized agents:

```
┌─────────────────────────────────────────┐
│     User Input / Streamlit UI            │
└────────────────┬────────────────────────┘
                 │
┌────────────────▼────────────────────────┐
│    Coordinator (app.py)                  │
│  - Manages agent execution               │
│  - Collects results                      │
│  - Presents to user                      │
└────────────────┬────────────────────────┘
                 │
    ┌────────────┼────────────┬────────────┐
    ▼            ▼            ▼            ▼
 ┌──────┐   ┌──────┐    ┌──────┐    ┌──────┐
 │Agent1│   │Agent2│    │Agent3│    │Agent4│
 │      │   │      │    │      │    │      │
 │Analys│   │Market│    │Data  │    │Recomm│
 │ysis  │   │      │    │Fetch │    │endat │
 └──┬───┘   └──┬───┘    └──┬───┘    └──┬───┘
    │          │           │           │
    └──────────┼───────────┼───────────┘
               ▼
    ┌─────────────────────┐
    │   Result Output     │
    │  Formatted Reports  │
    └─────────────────────┘
```

---

## Agent Specifications

### 1. Analysis Agent 📈

**Purpose**: Deep portfolio analysis and risk assessment

**Inputs**:
```python
{
    "portfolio": {
        "holdings": {"AAPL": {...}, "MSFT": {...}, ...},
        "total_value": 500000.0,
        "sector_allocation": {"Technology": 30.5, ...}
    }
}
```

**Processing**:
- Calculate portfolio metrics (beta, volatility)
- Analyze sector concentration
- Identify risk factors
- Assess diversification

**Outputs**:
```
Portfolio Analysis Report
├── Total Value & Holdings
├── Sector Allocation Breakdown
├── Risk Assessment
│  ├── Concentration Risks
│  ├── Diversification Score
│  └── Volatility Analysis
└── Key Findings
```

**Code Location**: `utils.py:analyze_holdings()`

**Customization Example**:
```python
def analyze_holdings(context: Dict[str, Any]) -> str:
    portfolio = context.get("portfolio", {})
    
    # Add your custom analysis logic
    custom_analysis = calculate_custom_metrics(portfolio)
    
    # Generate custom report
    return format_analysis_report(custom_analysis)
```

---

### 2. Market Analysis Agent 🌍

**Purpose**: Monitor and interpret market conditions

**Inputs**:
```python
{
    "market": {
        "conditions": {
            "interest_rate": 5.25,
            "inflation_rate": 3.2,
            "unemployment_rate": 3.8,
            "vix_index": 18.5,
            "market_trend": "Bullish with consolidation"
        },
        "sector_performance": {
            "Technology": 12.5,
            "Finance": 8.3,
            ...
        }
    }
}
```

**Processing**:
- Analyze macro indicators
- Evaluate Fed policy
- Track sector performance
- Assess market sentiment

**Outputs**:
```
Market Analysis
├── Economic Indicators
│  ├── Interest Rates
│  ├── Inflation Trends
│  └── Employment
├── Sector Performance
│  └── YTD Returns
├── Market Outlook
└── Policy Implications
```

**Code Location**: `utils.py:analyze_market_conditions()`

**Customization Example**:
```python
def analyze_market_conditions(context: Dict[str, Any]) -> str:
    # Fetch real market data
    real_market_data = fetch_from_api()
    
    # Analyze with ML model
    predictions = ml_model.predict(real_market_data)
    
    return format_market_report(predictions)
```

---

### 3. Data Ingestion Agent 📥

**Purpose**: Fetch and validate data sources

**Inputs**:
```python
{
    "data_sources": [
        "portfolio_db",
        "rating_changes",
        "analyst_reports",
        "market_feeds"
    ]
}
```

**Processing**:
- Query data sources
- Validate data quality
- Track rating changes
- Update portfolio status

**Outputs**:
```
Data Ingestion Report
├── Data Freshness
├── Holdings Status
├── Recent Rating Changes
│  ├── Upgrades
│  └── Downgrades
└── Data Quality Metrics
```

**Code Location**: `utils.py:fetch_portfolio_data()`

**Customization Example**:
```python
def fetch_portfolio_data(context: Dict[str, Any]) -> str:
    # Connect to real database
    db = connect_to_database()
    
    # Fetch fresh data
    holdings = db.query("SELECT * FROM holdings")
    ratings = db.query("SELECT * FROM rating_changes WHERE date=TODAY()")
    
    # Validate and report
    return generate_ingestion_report(holdings, ratings)
```

---

### 4. Recommendation Agent 💡

**Purpose**: Generate actionable portfolio recommendations

**Inputs**:
```python
{
    "portfolio": {...},
    "market": {...},
    "risk_profile": "Moderate",
    "previous_recommendations": [...]
}
```

**Processing**:
- Analyze portfolio vs. targets
- Consider market conditions
- Apply risk profile constraints
- Generate ranked recommendations
- Provide clear rationale

**Outputs**:
```
Portfolio Recommendations
├── Current Position Assessment
├── Recommended Actions (Ranked)
│  ├── High Priority
│  │  ├── Action: Reduce AAPL 15%
│  │  ├── Rationale: Valuation concerns
│  │  └── Impact: +2.3% risk-adjusted return
│  ├── Medium Priority
│  └── Low Priority (Maintenance)
├── Risk Management
└── Implementation Timeline
```

**Code Location**: `utils.py:generate_recommendations()`

**Customization Example**:
```python
def generate_recommendations(context: Dict[str, Any]) -> str:
    portfolio = context.get("portfolio")
    risk_profile = context.get("risk_profile")
    
    # Run optimization algorithm
    optimizer = PortfolioOptimizer(risk_profile)
    optimal_allocation = optimizer.optimize(portfolio)
    
    # Generate recommendations
    recommendations = generate_rebalance_plan(
        current=portfolio,
        target=optimal_allocation
    )
    
    return format_recommendations(recommendations)
```

---

## Agent Communication Protocol

### Context Object Structure

All agents receive a unified context object:

```python
context = {
    # Portfolio data
    "portfolio": {
        "holdings": Dict[str, Dict],
        "total_value": float,
        "sector_allocation": Dict[str, float],
    },
    
    # Market data
    "market": {
        "conditions": Dict[str, Any],
        "sector_performance": Dict[str, float],
        "economic_indicators": Dict[str, Any],
    },
    
    # User preferences
    "risk_profile": "Conservative|Moderate|Aggressive",
    "rebalance_frequency": str,
    "notification_preferences": Dict,
    
    # Analysis options
    "analysis_type": str,
    "date_range": tuple,
}
```

### Agent Interface

Each agent follows this interface:

```python
def agent_function(context: Dict[str, Any]) -> str:
    """
    Process portfolio data and return formatted report.
    
    Args:
        context: Unified context dict with all needed data
    
    Returns:
        Formatted markdown string for display
    """
    # 1. Extract relevant data from context
    # 2. Perform analysis/processing
    # 3. Generate insights
    # 4. Format output
    # 5. Return markdown string
    pass
```

---

## Extending the System

### Adding a New Agent

1. **Define Agent Function**
```python
# In utils.py
def my_custom_agent(context: Dict[str, Any]) -> str:
    """Custom agent for special analysis."""
    
    # Extract data
    portfolio = context.get("portfolio", {})
    market = context.get("market", {})
    
    # Perform analysis
    results = my_analysis_logic(portfolio, market)
    
    # Format output
    report = f"""
    ### My Custom Agent Report
    
    **Finding 1**: {results['finding1']}
    **Finding 2**: {results['finding2']}
    """
    
    return report
```

2. **Register Agent**
```python
# In simulate_agent_call()
responses = {
    "analysis": analyze_holdings(context),
    "market": analyze_market_conditions(context),
    "ingestion": fetch_portfolio_data(context),
    "recommendation": generate_recommendations(context),
    "custom": my_custom_agent(context),  # Add here
}
```

3. **Add UI Control**
```python
# In app.py analysis_page()
with col5:
    run_custom = st.checkbox("🎯 Custom Agent", value=True)

if run_custom:
    st.markdown("### 🎯 Custom Agent")
    custom_result = my_custom_agent(context)
    st.markdown(custom_result)
```

---

## Real OpenAI Integration

### Using GPT-4 as Agent

```python
from openai import OpenAI

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def gpt4_analysis_agent(context: Dict[str, Any]) -> str:
    """Use GPT-4 as analysis agent."""
    
    portfolio_summary = json.dumps(context["portfolio"], indent=2)
    
    response = client.chat.completions.create(
        model="gpt-4",
        messages=[
            {
                "role": "system",
                "content": """You are an expert portfolio analyst with 20+ years 
                of experience in investment management. Analyze the provided portfolio 
                and provide detailed insights on risks, opportunities, and optimization."""
            },
            {
                "role": "user",
                "content": f"Analyze this portfolio:\n\n{portfolio_summary}"
            }
        ],
        temperature=0.7,
        max_tokens=1500
    )
    
    return response.choices[0].message.content
```

### Agent Prompts for Different Tasks

```python
# Analysis Agent System Prompt
ANALYSIS_PROMPT = """You are a portfolio risk analyst. Analyze:
1. Sector concentration and diversification
2. Individual stock risks
3. Portfolio correlation
4. Asset allocation efficiency
Provide specific, actionable insights."""

# Market Agent System Prompt
MARKET_PROMPT = """You are a macroeconomic analyst. Analyze:
1. Current economic conditions
2. Fed policy implications
3. Sector performance drivers
4. Market outlook and risks
Connect macro trends to portfolio implications."""

# Recommendation Agent System Prompt
RECOMMENDATION_PROMPT = """You are an investment advisor. Generate:
1. Specific buy/sell/hold recommendations
2. Clear rationale for each action
3. Risk/reward assessment
4. Implementation priority
Focus on practical, executable recommendations."""
```

---

## Agent Orchestration Patterns

### Sequential Execution
```python
# Analysis → Market → Ingestion → Recommendation
results = []
for agent_name in ["analysis", "market", "ingestion", "recommendation"]:
    result = run_agent(agent_name, context)
    results.append(result)
    context["previous_results"] = results  # Use prior results
```

### Parallel Execution
```python
# All agents run simultaneously
from concurrent.futures import ThreadPoolExecutor

agents = ["analysis", "market", "ingestion", "recommendation"]
with ThreadPoolExecutor(max_workers=4) as executor:
    results = list(executor.map(
        lambda a: run_agent(a, context),
        agents
    ))
```

### Conditional Execution
```python
# Run based on conditions
if market_conditions.volatility > threshold:
    run_agent("market", context)
    
if portfolio.needs_rebalancing:
    run_agent("recommendation", context)
```

---

## Error Handling & Fallbacks

```python
def robust_agent_call(agent_name: str, context: Dict[str, Any]) -> str:
    """Call agent with error handling and fallbacks."""
    
    try:
        # Try to run agent
        result = run_agent(agent_name, context)
        
        # Validate result
        if not result or len(result) < 10:
            raise ValueError("Agent returned empty result")
            
        return result
        
    except Exception as e:
        print(f"Error in {agent_name}: {e}")
        
        # Fallback to mock response
        return get_mock_response(agent_name, context)
```

---

## Performance Optimization

### Caching Agent Results
```python
import hashlib
from datetime import datetime, timedelta

cache = {}
cache_ttl = timedelta(minutes=5)

def cached_agent_call(agent_name: str, context: Dict) -> str:
    """Cache agent results to reduce API calls."""
    
    # Create cache key
    context_hash = hashlib.md5(
        json.dumps(context, sort_keys=True).encode()
    ).hexdigest()
    key = f"{agent_name}_{context_hash}"
    
    # Check cache
    if key in cache:
        cached_time, cached_result = cache[key]
        if datetime.now() - cached_time < cache_ttl:
            return cached_result
    
    # Run agent
    result = run_agent(agent_name, context)
    
    # Store in cache
    cache[key] = (datetime.now(), result)
    
    return result
```

### Batch Processing
```python
def batch_analyze_portfolios(portfolios: List[Dict]) -> List[str]:
    """Analyze multiple portfolios efficiently."""
    
    batch_context = {
        "portfolios": portfolios,
        "batch_mode": True
    }
    
    return run_agent("batch_analysis", batch_context)
```

---

## Testing Agents

### Unit Tests
```python
def test_analysis_agent():
    context = {
        "portfolio": {
            "holdings": {"AAPL": {...}},
            "total_value": 100000
        }
    }
    
    result = analyze_holdings(context)
    
    assert "Portfolio Analysis" in result
    assert "Sector Allocation" in result
    assert len(result) > 100
```

### Integration Tests
```python
def test_full_pipeline():
    context = build_test_context()
    
    results = []
    for agent in ["analysis", "market", "ingestion", "recommendation"]:
        result = simulate_agent_call(agent, context)
        results.append(result)
        assert result is not None
    
    # Verify all agents completed
    assert len(results) == 4
```

---

## Agent Monitoring

```python
class AgentMonitor:
    def __init__(self):
        self.metrics = {}
    
    def log_agent_call(self, agent_name: str, duration: float, success: bool):
        """Track agent performance."""
        if agent_name not in self.metrics:
            self.metrics[agent_name] = []
        
        self.metrics[agent_name].append({
            "timestamp": datetime.now(),
            "duration": duration,
            "success": success
        })
    
    def get_stats(self, agent_name: str) -> Dict:
        """Get agent performance stats."""
        calls = self.metrics.get(agent_name, [])
        successful = sum(1 for c in calls if c["success"])
        avg_duration = sum(c["duration"] for c in calls) / len(calls) if calls else 0
        
        return {
            "total_calls": len(calls),
            "success_rate": successful / len(calls) if calls else 0,
            "avg_duration": avg_duration
        }

monitor = AgentMonitor()
```

---

## Summary

The multi-agent architecture provides:
- **Modularity**: Each agent handles specific tasks
- **Scalability**: Easy to add new agents
- **Flexibility**: Switch between mock and real APIs
- **Maintainability**: Clear separation of concerns
- **Extensibility**: Rich customization options

Use this guide to understand, extend, and optimize your agents! 🚀

---

**Last Updated**: June 2026
