@echo off
title Enhanced Financial Analysis System
color 0A

echo.
echo ╔════════════════════════════════════════════════════════════════╗
echo ║                Enhanced Financial Analysis System              ║
echo ║                    Restored Original Functionality            ║
echo ╚════════════════════════════════════════════════════════════════╝
echo.

echo 🚀 Features:
echo    📊 5-Agent CrewAI Analysis System
echo    📈 Real-time Charts and Technical Analysis
echo    🏢 Enhanced Peer Comparison (25+ Industries)
echo    📋 Comprehensive Investment Reports
echo    💹 Live Market Data Integration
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
echo 🌐 Starting Enhanced API Server (Port 8000)...
cd backend
start "Enhanced Financial API" cmd /k "conda activate finance-ai-env && python api_server_enhanced.py"

timeout /t 3 /nobreak >nul
cd..

echo.
echo ✅ API server is starting...
echo.
echo 📋 Server Information:
echo    API Endpoint: http://127.0.0.1:8000
echo    Health Check: http://127.0.0.1:8000/health
echo    Features: http://127.0.0.1:8000/features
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
    echo    • All charts and graphs should now work
    echo    • Enhanced peer comparison for 25+ industries
    echo    • Comprehensive real-time analysis
    echo    • Professional investment reports
) else (
    echo.
    echo ℹ️  API server is running. Start frontend manually when ready:
    echo    cd frontend\frontend-main
    echo    npm run dev
)

echo.
echo Press any key to exit...
pause >nul