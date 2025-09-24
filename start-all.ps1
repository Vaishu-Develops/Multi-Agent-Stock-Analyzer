# PowerShell startup script for Financial Analyst AI
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  Financial Analyst AI - PowerShell Startup" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan

# Check if we're in the right directory
if (-not (Test-Path "api_server.py")) {
    Write-Host "❌ ERROR: Not in the correct directory" -ForegroundColor Red
    Write-Host "Please run this from D:\FinancialAnalyst" -ForegroundColor Red
    Write-Host "Current directory: $(Get-Location)" -ForegroundColor Red
    Read-Host "Press Enter to exit"
    exit 1
}

# Function to start API server
function Start-APIServer {
    Write-Host "🚀 Starting API Server..." -ForegroundColor Green
    
    # Try to activate conda environment
    try {
        & conda activate finance-ai-env 2>$null
        if ($LASTEXITCODE -eq 0) {
            Write-Host "✅ Conda environment activated" -ForegroundColor Green
        } else {
            Write-Host "⚠️  Using system Python (conda not available)" -ForegroundColor Yellow
        }
    } catch {
        Write-Host "⚠️  Using system Python (conda not available)" -ForegroundColor Yellow
    }
    
    # Check Python packages
    try {
        & python -c "import fastapi, uvicorn, yfinance, pydantic; print('✅ All packages available')" 2>$null
        if ($LASTEXITCODE -ne 0) {
            Write-Host "❌ Missing required packages" -ForegroundColor Red
            Write-Host "Please install: pip install fastapi uvicorn yfinance pydantic python-dotenv" -ForegroundColor Red
            return $false
        }
    } catch {
        Write-Host "❌ Python package check failed" -ForegroundColor Red
        return $false
    }
    
    # Start API server in new window
    Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd 'D:\FinancialAnalyst'; python api_server.py" -WindowStyle Normal
    return $true
}

# Function to start frontend
function Start-Frontend {
    Write-Host "🚀 Starting Frontend..." -ForegroundColor Green
    
    # Check if frontend directory exists
    if (-not (Test-Path "frontend\frontend-main\package.json")) {
        Write-Host "❌ Frontend directory not found" -ForegroundColor Red
        return $false
    }
    
    # Start frontend in new window
    Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd 'D:\FinancialAnalyst\frontend\frontend-main'; npm run dev" -WindowStyle Normal
    return $true
}

# Start API server
if (Start-APIServer) {
    Write-Host "⏳ Waiting for API server to start..." -ForegroundColor Yellow
    Start-Sleep -Seconds 8
    
    # Test API connection
    try {
        $response = Invoke-RestMethod -Uri "http://localhost:8000/health" -TimeoutSec 5
        Write-Host "✅ API server is responding" -ForegroundColor Green
    } catch {
        Write-Host "⚠️  API server may still be starting..." -ForegroundColor Yellow
    }
    
    # Start frontend
    if (Start-Frontend) {
        Write-Host ""
        Write-Host "✅ Both servers are starting in separate windows" -ForegroundColor Green
        Write-Host ""
        Write-Host "📋 Quick Reference:" -ForegroundColor Cyan
        Write-Host "  • API Server: http://localhost:8000" -ForegroundColor White
        Write-Host "  • Frontend: http://localhost:5173 or http://localhost:5174" -ForegroundColor White
        Write-Host "  • API Health: http://localhost:8000/health" -ForegroundColor White
        Write-Host "  • API Docs: http://localhost:8000/docs" -ForegroundColor White
        Write-Host ""
        Write-Host "💡 Tips:" -ForegroundColor Cyan
        Write-Host "  • Wait 60-90 seconds for full startup" -ForegroundColor White
        Write-Host "  • Keep both PowerShell windows open" -ForegroundColor White
        Write-Host "  • Press Ctrl+C in windows to stop servers" -ForegroundColor White
        Write-Host ""
        Write-Host "🔧 If issues occur, use manual method:" -ForegroundColor Cyan
        Write-Host "  Terminal 1: python api_server.py" -ForegroundColor White
        Write-Host "  Terminal 2: cd frontend\frontend-main && npm run dev" -ForegroundColor White
    } else {
        Write-Host "❌ Failed to start frontend" -ForegroundColor Red
    }
} else {
    Write-Host "❌ Failed to start API server" -ForegroundColor Red
}

Write-Host ""
Read-Host "Press Enter to exit"
