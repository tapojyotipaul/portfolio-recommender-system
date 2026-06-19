# Setup and Running Guide 🚀

Complete guide to set up and run the Portfolio Intelligence System.

## Prerequisites

- Python 3.8 or higher
- pip (Python package manager)
- ~2GB free disk space
- 100MB RAM minimum

## Installation Steps

### 1. Clone or Download Project

```bash
# If cloning from git
git clone <repo-url>
cd portfolio-recommender-system

# Or navigate to existing directory
cd portfolio-recommender-system
```

### 2. Create Virtual Environment

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate

# On macOS/Linux:
source venv/bin/activate
```

After activation, you should see `(venv)` in your terminal prompt.

### 3. Install Dependencies

```bash
# Upgrade pip (recommended)
python -m pip install --upgrade pip

# Install all dependencies
pip install -r requirements.txt
```

This installs:
- **streamlit** (1.28.0) - Web framework
- **openai** (1.3.0) - AI integration
- **pandas** (2.1.1) - Data analysis
- **python-dotenv** (1.0.0) - Configuration
- Plus development tools (pytest, black, flake8)

### 4. (Optional) Configure Environment

For production use with real OpenAI API:

```bash
# Copy example environment file
cp .env.example .env

# Edit .env file
# Add your OpenAI API key:
# OPENAI_API_KEY=sk-your-actual-key-here

# Set environment
# ENVIRONMENT=production
```

For development, default mock data is used (no API key needed).

## Running the Application

### Start the Streamlit App

```bash
# From project root directory
streamlit run app.py
```

**Output:**
```
  You can now view your Streamlit app in your browser.

  Local URL: http://localhost:8501
  Network URL: http://xxx.xxx.xxx.xxx:8501
```

### Open in Browser

Automatically opens at `http://localhost:8501`, or:
- Click the Network URL link
- Or manually type `localhost:8501` in your browser

### Access Features

Once running, navigate to:

1. **Home Dashboard** 🏠
   - Portfolio overview
   - Sector allocation
   - Market conditions
   - Quick action buttons

2. **Multi-Agent Analysis** 🔍
   - Select analysis agents to run
   - View individual agent reports
   - See detailed insights

3. **AI Recommendations** 💡
   - Select risk profile
   - Generate recommendations
   - Review action items
   - Compare risk metrics

4. **Settings** ⚙️
   - Configure preferences
   - Manage notifications
   - Export portfolio data

## Verification & Testing

### 1. Verify Installation

```bash
# Check Python version
python --version
# Should be 3.8+

# Check virtual environment
which python  # or 'where python' on Windows
# Should show path to venv/bin/python

# List installed packages
pip list | grep streamlit
# Should show streamlit 1.28.0
```

### 2. Test Module Imports

```bash
# Test core modules import correctly
python -c "
from src.config import settings
from src.models import Portfolio
from src.services import PortfolioService
from src.agents import AnalysisAgent
from src.orchestrator import orchestrator
print('SUCCESS: All modules import correctly')
"
```

### 3. Test Agent Execution

```bash
# Test agent functionality
python << 'EOF'
from src.services import PortfolioService
from src.orchestrator import orchestrator

# Load portfolio
portfolio = PortfolioService.load_portfolio()
print(f"Portfolio: ${portfolio.total_value:,.2f}")
print(f"Holdings: {portfolio.total_holdings}")

# Run analysis agent
results = orchestrator.execute_specific_agents(["analysis"])
print(f"Analysis Agent: OK")
print(f"Result: {len(results['analysis'])} chars generated")
EOF
```

### 4. Run Tests

```bash
# Install test dependencies
pip install pytest pytest-cov

# Run all tests
pytest

# Run with coverage report
pytest --cov=src

# Run specific test file
pytest tests/test_agents.py

# Run with verbose output
pytest -v
```

## Troubleshooting

### Issue: "ModuleNotFoundError: No module named 'streamlit'"

**Solution:**
```bash
# Ensure virtual environment is activated
# Windows: venv\Scripts\activate
# macOS/Linux: source venv/bin/activate

# Reinstall requirements
pip install -r requirements.txt
```

### Issue: Port 8501 Already in Use

**Solution:**
```bash
# Run on different port
streamlit run app.py --server.port 8502

# Or find and kill process on 8501
# Windows: netstat -ano | findstr :8501
# macOS/Linux: lsof -i :8501
```

### Issue: Streamlit Won't Start

**Solution:**
```bash
# Clear Streamlit cache
streamlit cache clear

# Run with debug mode
streamlit run app.py --logger.level=debug

# Check logs in logs/app.log
cat logs/app.log
```

### Issue: Agent Execution Fails

**Solution:**
```bash
# Verify mock data is available
python -c "from src.config import MOCK_HOLDINGS; print(len(MOCK_HOLDINGS))"
# Should print: 8

# Check portfolio loads
python -c "from src.services import PortfolioService; print(PortfolioService.load_portfolio())"
# Should show portfolio details
```

### Issue: API Rate Limit (when using real OpenAI)

**Solution:**
```bash
# Check your API key is valid
# Verify in .env file: OPENAI_API_KEY=sk-...

# Check OpenAI account quota at platform.openai.com

# Use mock data for development (set USE_MOCK_DATA=True in settings)
```

## Performance Tips

### For Better Performance

1. **Run with Production Settings**
   ```bash
   ENVIRONMENT=production streamlit run app.py
   ```

2. **Increase Cache TTL**
   Edit `src/config/settings.py`:
   ```python
   CACHE_TTL_SECONDS = 600  # 10 minutes instead of 5
   ```

3. **Disable Logging**
   ```python
   LOG_LEVEL = "WARNING"  # Only warnings and errors
   ```

4. **Use Real Database** (Future)
   ```bash
   DATABASE_URL=postgresql://user:pw@host/db
   ```

## Development Workflow

### 1. Make Changes

Edit files in `src/` directory:
```bash
# Edit a module
nano src/agents/analysis.py
```

### 2. Streamlit Auto-Reload

Streamlit automatically reloads when files change. You'll see:
```
Source file has changed. Rerunning...
```

### 3. Test Changes

```bash
# Run specific test
pytest tests/test_agents.py::TestAnalysisAgent

# Or run app to see UI changes
streamlit run app.py
```

### 4. Check Code Quality

```bash
# Format code
black src/

# Check linting
flake8 src/

# Type checking
mypy src/
```

### 5. Commit Changes

```bash
git add -A
git commit -m "Feature: description of changes"
```

## Docker Setup (Optional)

### Build Docker Image

```bash
docker build -t portfolio-recommender .
```

### Run Container

```bash
docker run -p 8501:8501 \
  -e OPENAI_API_KEY="sk-your-key" \
  portfolio-recommender
```

Access at `http://localhost:8501`

## Production Deployment

### Streamlit Cloud

1. Push code to GitHub
2. Visit https://share.streamlit.io
3. Select repository and branch
4. Set environment variables in secrets
5. Click "Deploy"

### AWS/GCP/Azure

1. Build Docker image
2. Push to container registry
3. Deploy to managed service:
   - AWS ECS / App Runner
   - GCP Cloud Run
   - Azure Container Instances
4. Set up domain name
5. Configure SSL/TLS

### On-Premises

1. Install Python 3.8+ on server
2. Clone repository
3. Create virtual environment
4. Install dependencies
5. Use systemd/supervisord for auto-restart
6. Set up Nginx as reverse proxy
7. Configure SSL certificate

## Monitoring

### View Logs

```bash
# Real-time logs
tail -f logs/app.log

# Last 100 lines
tail -100 logs/app.log

# Search for errors
grep ERROR logs/app.log

# Today's logs
grep "$(date +%Y-%m-%d)" logs/app.log
```

### Check Performance

```bash
# Monitor during test run
# In another terminal:
watch -n 1 'ps aux | grep streamlit'

# Check memory usage
python -c "
import psutil
process = psutil.Process()
print(f'Memory: {process.memory_info().rss / 1024 / 1024:.1f} MB')
"
```

## Common Commands Reference

```bash
# Activate virtual environment
source venv/bin/activate  # macOS/Linux
venv\Scripts\activate     # Windows

# Run application
streamlit run app.py

# Run tests
pytest

# Install packages
pip install package-name

# View installed packages
pip list

# Export requirements
pip freeze > requirements.txt

# Deactivate virtual environment
deactivate
```

## Next Steps

After successful setup:

1. **Explore Features**
   - Run portfolio analysis
   - Get AI recommendations
   - Customize settings

2. **Integrate Real Data**
   - Add OpenAI API key to .env
   - Configure market data source (yfinance)
   - Set up database (PostgreSQL)

3. **Extend Functionality**
   - Add new agents (src/agents/)
   - Create additional pages (src/ui/pages/)
   - Add business logic (src/services/)

4. **Deploy to Production**
   - Choose deployment platform
   - Set up monitoring
   - Configure backups

## Support & Documentation

- **Quick Start**: See [QUICKSTART.md](QUICKSTART.md)
- **Architecture**: See [ARCHITECTURE.md](ARCHITECTURE.md)
- **Agents Guide**: See [AGENTS.md](AGENTS.md)
- **README**: See [README.md](README.md)
- **Project Summary**: See [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md)

## Need Help?

If something doesn't work:

1. **Check Logs**: `tail -f logs/app.log`
2. **Verify Environment**: `pip list`
3. **Test Imports**: `python -c "from src import ..."`
4. **Review Documentation**: Check relevant .md file
5. **Check Issue Tracker**: GitHub issues
6. **Create New Issue**: With error details and logs

---

**You're all set!** 🎉 The application is now ready to use.

For continuous development, refer to [ARCHITECTURE.md](ARCHITECTURE.md) for the system design and [AGENTS.md](AGENTS.md) for agent customization.
