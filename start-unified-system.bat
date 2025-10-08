@echo off
title Unified Financial Analysis System v3.0
color 0A

echo.
echo ╔══════════════════════════════════════════════════════════════╗
echo ║           Unified Financial Analysis System v3.0             ║
echo ║              Single Server, Dual Speed Analysis             ║
echo ╚══════════════════════════════════════════════════════════════╝
echo.

echo 🚀 Features:
echo    ⚡ Fast Analysis: ^<3 second responses for VEON, AAPL, TSLA
echo    🤖 Comprehensive Analysis: Full CrewAI multi-agent system
echo    🔄 Smart fallback: Always provides response
echo    🌐 Single unified API on port 8000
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
echo 🌐 Starting Unified API Server (Port 8000)...
start "Unified Financial API" cmd /k "conda activate finance-ai-env && python unified_api_server.py"

timeout /t 3 /nobreak >nul

echo.
echo ✅ Unified server is starting...
echo.
echo 📋 Server Information:
echo    API Endpoint: http://127.0.0.1:8000
echo    Health Check: http://127.0.0.1:8000/health
echo    Features: http://127.0.0.1:8000/features
echo.
echo 🎯 Analysis Types:
echo    Fast Mode: analysis_type="fast" (^<3 seconds)
echo    Comprehensive Mode: analysis_type="comprehensive" (30-60 seconds)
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
    echo 💡 Usage:
    echo    • VEON, AAPL, TSLA: Instant responses
    echo    • Other stocks: Fast generic or comprehensive analysis
    echo    • Frontend automatically uses optimal mode
) else (
    echo.
    echo ℹ️  API server is running. Start frontend manually when ready:
    echo    cd frontend\frontend-main
    echo    npm run dev
)

echo.
echo Press any key to exit...
pause >nul