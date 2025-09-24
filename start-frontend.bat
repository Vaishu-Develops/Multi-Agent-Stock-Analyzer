@echo off
echo ========================================
echo   Starting Financial Analyst AI Frontend
echo ========================================

REM Navigate to frontend directory
cd /d "D:\FinancialAnalyst\frontend\frontend-main"

REM Check if package.json exists
if not exist "package.json" (
    echo ERROR: package.json not found in frontend directory
    echo Current directory: %CD%
    pause
    exit /b 1
)

echo ✅ Found package.json

REM Check if node_modules exists
if not exist "node_modules" (
    echo 📦 Installing dependencies...
    npm install --legacy-peer-deps
    if %errorlevel% neq 0 (
        echo ERROR: Failed to install dependencies
        pause
        exit /b 1
    )
)

echo ✅ Dependencies ready

REM Start the frontend development server
echo 🚀 Starting frontend development server
echo The app will open at http://localhost:5173 or http://localhost:5174
echo Press Ctrl+C to stop the server
echo.
npm run dev

pause
