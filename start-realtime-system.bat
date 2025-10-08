@echo off
title Real-Time Financial Analysis System
color 0A

echo.
echo ╔═══════════════════════════════════════════════════════════════╗
echo ║            Real-Time Financial Analysis System                ║
echo ║              Extended Timeouts - Live Data Only              ║
echo ╚═══════════════════════════════════════════════════════════════╝
echo.

echo 🌐 Features:
echo    📊 Real-time market data via YFinance API
echo    ⏱️ Extended timeouts: Up to 5 minutes for comprehensive analysis
echo    🤖 CrewAI 5-agent analysis system
echo    🚫 No cached/fallback data - live market data only
echo.

echo ⏱️ Extended Timeout Configuration:
echo    • Company Analysis: 120 seconds (2 minutes)
echo    • Technical Analysis: 90 seconds (1.5 minutes)  
echo    • Financial Analysis: 90 seconds (1.5 minutes)
echo    • Total Analysis: 300 seconds (5 minutes maximum)
echo.

REM Check if conda environment exists
conda info --envs | findstr "finance-ai-env" >nul
if %errorlevel% neq 0 (
    echo ❌ Conda environment 'finance-ai-env' not found
    echo Please run the setup script first
    pause
    exit /b 1
)

echo 📦 Activating conda environment...
call conda activate finance-ai-env

echo.
echo 🌐 Starting Real-Time API Server (Port 8000)...
start "Real-Time Financial API" cmd /k "conda activate finance-ai-env && python realtime_api_server.py"

timeout /t 5 /nobreak >nul

echo.
echo ✅ Real-time server is starting...
echo.
echo 📋 Server Information:
echo    API Endpoint: http://127.0.0.1:8000
echo    Health Check: http://127.0.0.1:8000/health
echo    Timeout Info: http://127.0.0.1:8000/timeouts
echo    Features: http://127.0.0.1:8000/features
echo.
echo ⚠️ Important Notes:
echo    • Analysis takes 1-5 minutes (real-time data processing)
echo    • No instant responses - comprehensive analysis only
echo    • Extended timeouts ensure high-quality live data
echo    • Be patient - quality takes time!
echo.
echo 🚀 Ready to start frontend? (y/n)
set /p choice="Enter choice: "

if /i "%choice%"=="y" (
    echo.
    echo 🎨 Starting Frontend...
    cd frontend\frontend-main
    start "Frontend Dev Server" cmd /k "npm run dev"
    echo.
    echo ✅ All services started!
    echo 🌐 Frontend: http://localhost:5173
    echo 📊 API Server: http://127.0.0.1:8000
    echo.
    echo 💡 Usage Tips:
    echo    • Enter any stock symbol (e.g., AAPL, TSLA, VEON)
    echo    • Wait 1-5 minutes for comprehensive real-time analysis
    echo    • All data is fetched live from market APIs
    echo    • No cached responses - fresh data every time
) else (
    echo.
    echo ℹ️  API server is running. Start frontend manually when ready:
    echo    cd frontend\frontend-main
    echo    npm run dev
)

echo.
echo Press any key to exit...
pause >nul