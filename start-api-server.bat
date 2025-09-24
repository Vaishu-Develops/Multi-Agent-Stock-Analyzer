@echo off
echo ========================================
echo   Starting Financial Analyst AI API
echo ========================================

REM Navigate to project directory first
cd /d "D:\FinancialAnalyst"

REM Check if api_server.py exists
if not exist "api_server.py" (
    echo ERROR: api_server.py not found in current directory
    echo Current directory: %CD%
    pause
    exit /b 1
)

echo ✅ Found api_server.py

REM Try to activate conda environment (optional)
echo 🔄 Attempting to activate conda environment...
call conda activate finance-ai-env 2>nul
if %errorlevel% neq 0 (
    echo ⚠️  Conda environment not activated, using system Python
    echo This might work if you have the required packages installed globally
) else (
    echo ✅ Conda environment activated successfully
)

REM Check if required packages are available
echo 🔍 Checking Python packages...
python -c "import fastapi, uvicorn, yfinance, pydantic; print('✅ All packages available')" 2>nul
if %errorlevel% neq 0 (
    echo ❌ Missing required packages. Please install:
    echo    pip install fastapi uvicorn yfinance pydantic python-dotenv
    pause
    exit /b 1
)

REM Start the API server
echo 🚀 Starting API server on http://localhost:8000
echo 📋 API Health: http://localhost:8000/health
echo 📋 API Docs: http://localhost:8000/docs
echo Press Ctrl+C to stop the server
echo.

REM Try python method first
echo 🔄 Attempting to start with Python...
python api_server.py
if %errorlevel% neq 0 (
    echo.
    echo ⚠️  Python method failed, trying uvicorn directly...
    uvicorn api_server:app --host 0.0.0.0 --port 8000 --reload
)

pause
