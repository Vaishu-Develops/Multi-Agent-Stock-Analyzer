@echo off
echo ========================================
echo   Financial Analyst AI - Complete Startup
echo ========================================

REM Check if we're in the right directory
if not exist "api_server.py" (
    echo ❌ ERROR: Not in the correct directory
    echo Please run this from D:\FinancialAnalyst
    echo Current directory: %CD%
    pause
    exit /b 1
)

REM Start API server in new window
echo 🚀 Starting API Server...
start "Financial Analyst API" cmd /k "cd /d D:\FinancialAnalyst && start-api-server.bat"

REM Wait longer for API to start
echo ⏳ Waiting for API server to start...
timeout /t 8 /nobreak >nul

REM Test if API is responding
echo 🔍 Testing API connection...
powershell -Command "try { Invoke-RestMethod -Uri 'http://localhost:8000/health' -TimeoutSec 5 | Out-Null; Write-Host '✅ API server is responding' } catch { Write-Host '⚠️  API server may still be starting...' }"

REM Start frontend in new window
echo 🚀 Starting Frontend...
start "Financial Analyst Frontend" cmd /k "cd /d D:\FinancialAnalyst && start-frontend.bat"

echo.
echo ✅ Both servers are starting in separate windows
echo.
echo 📋 Quick Reference:
echo   • API Server: http://localhost:8000
echo   • Frontend: http://localhost:5173 or http://localhost:5174
echo   • API Health: http://localhost:8000/health
echo   • API Docs: http://localhost:8000/docs
echo.
echo 💡 Tips:
echo   • Wait for both servers to fully start (60-90 seconds)
echo   • Check API health at http://localhost:8000/health
echo   • Keep both terminal windows open while using the app
echo   • Close terminals or press Ctrl+C to stop servers
echo.
echo 🔧 If API errors occur:
echo   • Close API terminal and restart it manually
echo   • Use: python api_server.py
echo.
pause
