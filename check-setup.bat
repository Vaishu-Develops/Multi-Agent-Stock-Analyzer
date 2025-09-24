@echo off
echo ========================================
echo   Financial Analyst AI - Setup Check
echo ========================================

REM Check conda environment
echo 🔍 Checking conda environment...
call conda activate finance-ai-env 2>nul
if %errorlevel% neq 0 (
    echo ❌ Conda environment 'finance-ai-env' not found
    echo 💡 Run: conda create -n finance-ai-env python=3.9
    goto :error
) else (
    echo ✅ Conda environment found
)

REM Check Python packages
echo.
echo 🔍 Checking Python packages...
python -c "import fastapi, uvicorn, yfinance, pydantic" 2>nul
if %errorlevel% neq 0 (
    echo ❌ Missing Python packages
    echo 💡 Run: pip install fastapi uvicorn yfinance pydantic python-dotenv
    goto :error
) else (
    echo ✅ Python packages installed
)

REM Check project files
echo.
echo 🔍 Checking project files...
if not exist "D:\FinancialAnalyst\api_server.py" (
    echo ❌ api_server.py not found
    goto :error
) else (
    echo ✅ API server file found
)

if not exist "D:\FinancialAnalyst\frontend\frontend-main\package.json" (
    echo ❌ Frontend package.json not found
    goto :error
) else (
    echo ✅ Frontend files found
)

REM Check Node.js
echo.
echo 🔍 Checking Node.js...
node --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Node.js not found
    echo 💡 Install Node.js from https://nodejs.org
    goto :error
) else (
    echo ✅ Node.js installed
)

echo.
echo ========================================
echo ✅ ALL CHECKS PASSED!
echo ========================================
echo.
echo 🚀 You can now run: start-all.bat
echo.
goto :end

:error
echo.
echo ========================================
echo ❌ SETUP ISSUES FOUND
echo ========================================
echo Please fix the issues above before running the application.
echo.

:end
pause
