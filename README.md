# 🤖 Multi-Agent Financial Analyst

![Python](https://img.shields.io/badge/python-v3.8+-blue.svg)
![FastAPI](https://img.shields.io/badge/FastAPI-0.68+-green.svg)
![React](https://img.shields.io/badge/React-18+-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)

A sophisticated AI-powered financial analysis system using **Meta's Llama 4 Maverick** model through SambaNova AI, orchestrated by **CrewAI** multi-agent framework. Get comprehensive stock analysis for global markets including US, Indian, European, Asian, and more.

## 🌟 Features

- **🌍 Global Market Coverage**: US, India, Europe, Asia, Canada, Australia, and more
- **🤖 Multi-Agent AI System**: Specialized agents for analysis and reporting
- **📊 Real-Time Data**: Live stock data via Yahoo Finance
- **📈 Interactive Dashboard**: Modern React frontend with animations
- **🚀 Fast API**: High-performance backend with FastAPI
- **📱 Responsive Design**: Works on desktop, tablet, and mobile
- **🔍 Smart Symbol Recognition**: Automatically detects stock exchanges

## 🏗️ Architecture

```
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────┐
│   React Frontend │    │   FastAPI Server │    │  CrewAI Agents  │
│   (Port 5173)   │◄───┤   (Port 8000)    │◄───┤  + Llama 4      │
└─────────────────┘    └──────────────────┘    └─────────────────┘
         │                       │                       │
         │                       │                       │
         ▼                       ▼                       ▼
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────┐
│  User Interface │    │  YFinance Tool   │    │ SambaNova AI    │
│  Components     │    │  Stock Data      │    │ API             │
└─────────────────┘    └──────────────────┘    └─────────────────┘
```

## 🚀 Quick Start

### Prerequisites

- Python 3.8+
- Node.js 16+
- SambaNova AI API key ([Get one here](https://cloud.sambanova.ai/))

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/financial-analyst-ai.git
cd financial-analyst-ai
```

### 2. Set Up Environment Variables

Create a `.env` file in the root directory:

```env
SAMBANOVA_API_KEY='your-api-key-here'
SAMBANOVA_BASE_URL='https://api.sambanova.ai/'
SAMBANOVA_AI_MODEL_ENDPOINT='/v1/chat/completions'
SAMBANOVA_AI_MODEL_NAME='Llama-4-Maverick-17B-128E-Instruct'
```

### 3. Install Python Dependencies

```bash
# Create and activate virtual environment
python -m venv finance-ai-env
# Windows
finance-ai-env\Scripts\activate
# macOS/Linux
source finance-ai-env/bin/activate

# Install packages
pip install -r requirements.txt
```

### 4. Install Frontend Dependencies

```bash
cd frontend/frontend-main
npm install
cd ../..
```

### 5. Start the Application

**Option A: Manual Start (Most Reliable)**
```bash
# Terminal 1: Start API Server
python api_server.py

# Terminal 2: Start Frontend
cd frontend/frontend-main
npm run dev
```

**Option B: Use the start scripts (Windows)**
```bash
# PowerShell
.\start-all.ps1

# Batch file (may have issues)
start-all.bat
```

### 6. Access the Application

- **Frontend**: http://localhost:5173
- **API Documentation**: http://localhost:8000/docs
- **Health Check**: http://localhost:8000/health

## 💼 Supported Markets & Examples

### 🇺🇸 United States
- **AAPL** (Apple Inc.)
- **MSFT** (Microsoft)
- **GOOGL** (Alphabet)
- **TSLA** (Tesla)

### 🇮🇳 India
- **RELIANCE** or **RELIANCE.NS** (Reliance Industries)
- **TCS** or **TCS.NS** (Tata Consultancy Services)
- **HDFCBANK.NS** (HDFC Bank)
- **INFY.NS** (Infosys)

### 🇪🇺 Europe
- **VOW3.DE** (Volkswagen - Germany)
- **BARC.L** (Barclays - UK)
- **AIR.PA** (Airbus - France)
- **ASML.AS** (ASML - Netherlands)

### 🇯🇵 Asia-Pacific
- **7203.T** (Toyota - Japan)
- **0700.HK** (Tencent - Hong Kong)
- **005930.KS** (Samsung - Korea)
- **BHP.AX** (BHP - Australia)

## 🛠️ API Usage

### Analyze a Stock

```bash
curl -X POST "http://localhost:8000/analyze" \
  -H "Content-Type: application/json" \
  -d '{"symbol": "AAPL"}'
```

### Get Basic Stock Info

```bash
curl "http://localhost:8000/stocks/AAPL/basic"
```

### Response Example

```json
{
  "company": "Apple Inc.",
  "symbol": "AAPL",
  "latest_price": 182.50,
  "latest_date": "2025-09-24",
  "market_cap": 2800000000000,
  "pe_ratio": 28.5,
  "rating": "Buy",
  "week_52_high": 195.50,
  "week_52_low": 140.20,
  "analysis_report": "Comprehensive AI analysis...",
  "timestamp": "2025-09-24T10:30:00"
}
```

## 🤖 AI Agents

### 📊 Stock Analysis Agent
- **Role**: Wall Street Financial Analyst
- **Capabilities**: 
  - Real-time data fetching
  - Technical analysis
  - Financial metrics calculation
  - Market trend analysis

### 📝 Report Writer Agent  
- **Role**: Financial Report Specialist
- **Capabilities**:
  - Professional report generation
  - Executive summaries
  - Risk assessments
  - Investment recommendations

## 📁 Project Structure

```
FinancialAnalyst/
├── 📄 README.md                    # This file
├── 🐍 main.py                      # CrewAI orchestration script
├── 🌐 api_server.py                # FastAPI backend server
├── 🔧 .env                         # Environment variables
├── 📦 requirements.txt             # Python dependencies
├── 🚀 start-all.bat               # Windows startup script
├── 📁 frontend/
│   └── frontend-main/
│       ├── 📄 package.json         # Node.js dependencies
│       ├── 📁 src/
│       │   ├── 📄 App.jsx          # Main React component
│       │   ├── 📁 components/      # UI components
│       │   └── 📁 store/           # State management
│       └── 📄 index.html
├── 📁 backend/
│   ├── 📄 requirements.txt
│   └── 📁 tools/
│       └── 🔧 financial_tools.py   # YFinance integration
└── 📁 __pycache__/                 # Python cache files
```

## 🔧 Configuration

### Environment Variables

| Variable | Description | Example |
|----------|-------------|---------|
| `SAMBANOVA_API_KEY` | Your SambaNova AI API key | `76d7b5ab-a967-4ec4-9d63-...` |
| `SAMBANOVA_BASE_URL` | SambaNova API base URL | `https://api.sambanova.ai/` |
| `SAMBANOVA_AI_MODEL_ENDPOINT` | Chat completions endpoint | `/v1/chat/completions` |
| `SAMBANOVA_AI_MODEL_NAME` | Model name | `Llama-4-Maverick-17B-128E-Instruct` |

### Frontend Configuration

The React frontend automatically connects to the API server on `localhost:8000`. To change this:

```javascript
// src/App.jsx
const API_BASE_URL = 'http://localhost:8000'; // Change this if needed
```

## 🔍 Troubleshooting

### Common Issues

1. **ModuleNotFoundError: No module named 'crewai'**
   ```bash
   pip install crewai
   ```

2. **API Key Error**
   - Verify your `.env` file exists and contains the correct API key
   - Check SambaNova AI account status

3. **Port Already in Use**
   ```bash
   # Change API port
   uvicorn api_server:app --port 8001
   
   # Change frontend port
   npm run dev -- --port 5174
   ```

4. **Stock Symbol Not Found**
   - Try adding exchange suffix (e.g., `RELIANCE.NS` instead of `RELIANCE`)
   - Verify symbol exists on Yahoo Finance

5. **API 500 Error (Internal Server Error)**
   - Use manual startup method instead of batch files
   - Check that conda environment is activated
   - Verify all environment variables are set

### Debug Mode

Enable detailed logging:

```bash
# Set environment variable
export LITELLM_LOG=DEBUG  # Linux/macOS
set LITELLM_LOG=DEBUG     # Windows
```

### Setup Verification

Run the setup check script:
```bash
# Windows
check-setup.bat

# Manual verification
conda activate finance-ai-env
python -c "import crewai, fastapi, yfinance"
```

## 📊 Performance Metrics

The dashboard includes real-time performance monitoring:
- **CLS** (Cumulative Layout Shift): < 0.1 (Excellent)
- **LCP** (Largest Contentful Paint): < 2.5s (Good)
- **FID** (First Input Delay): < 100ms (Excellent)

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **Meta** for Llama 4 Maverick model
- **SambaNova AI** for inference infrastructure
- **CrewAI** for multi-agent orchestration
- **Yahoo Finance** for stock data
- **FastAPI** and **React** communities

## 📞 Support

- 🐛 Issues: [GitHub Issues](https://github.com/yourusername/financial-analyst-ai/issues)
- 💬 Discussions: [GitHub Discussions](https://github.com/yourusername/financial-analyst-ai/discussions)

## 🔮 Roadmap

- [ ] Portfolio analysis
- [ ] Technical indicators  
- [ ] Email notifications
- [ ] Mobile app
- [ ] More AI models
- [ ] Backtesting features

---

⭐ **Star this repo if it helped you!**

*Built with ❤️ using Meta's Llama 4, SambaNova AI, and CrewAI*
pip install fastapi uvicorn yfinance pydantic python-dotenv
```

### **Problem: Frontend Won't Start**
```bash
# Solution 1: Reinstall dependencies
cd frontend/frontend-main
npm install --legacy-peer-deps

# Solution 2: Clear cache
npm run build
rm -rf node_modules/.vite
```

### **Problem: CORS Errors**
- Make sure both API server (port 8000) and frontend (port 5173) are running
- The Vite proxy should handle CORS automatically

### **Problem: 500 API Errors**
- Check if API server is running: http://localhost:8000/health
- Restart API server: Close terminal and run `start-api-server.bat`

## 🔄 Daily Workflow

### **Starting Work:**
1. Open VS Code in project folder
2. Run `start-all.bat` OR use individual scripts
3. Wait for servers to start
4. Open http://localhost:5173

### **Stopping Work:**
1. Press `Ctrl+C` in both terminal windows
2. Close terminal windows
3. Close VS Code

### **Restarting After Issues:**
1. Close all terminals
2. Run `check-setup.bat` to verify setup
3. Run `start-all.bat` to restart everything

## 📁 Project Structure

```
D:\FinancialAnalyst\
├── api_server.py              # FastAPI backend server
├── start-all.bat             # Start both servers
├── start-api-server.bat      # Start API only
├── start-frontend.bat        # Start frontend only
├── check-setup.bat           # Verify setup
├── frontend/
│   └── frontend-main/
│       ├── src/              # React source code
│       ├── public/           # Static assets
│       ├── package.json      # Dependencies
│       └── vite.config.js    # Vite configuration
└── README.md                 # This file
```

## 🎯 Features

- **Real-time Stock Analysis**: AI-powered analysis of any stock symbol
- **Interactive UI**: Modern React interface with animations
- **SEO Optimized**: Full SEO/AEO/GEO optimization
- **PWA Ready**: Installable web app with offline support
- **Performance Optimized**: Fast loading with skeleton screens

## 🔑 API Endpoints

- `GET /health` - Health check
- `POST /analyze` - Analyze stock (requires JSON: `{"symbol": "AAPL"}`)
- `GET /docs` - Interactive API documentation

## 💡 Tips

- Keep both terminal windows open while using the app
- Use `start-all.bat` for quickest startup
- Check `http://localhost:8000/health` if API issues occur
- Frontend auto-reloads on code changes
- API server auto-reloads on code changes

## 🆘 Need Help?

1. Run `check-setup.bat` first
2. Check both servers are running
3. Verify URLs are accessible
4. Restart with `start-all.bat`
