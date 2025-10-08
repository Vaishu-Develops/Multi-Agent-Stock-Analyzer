from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional
import json
from datetime import datetime
import sys
import os

# Add the backend directory to the Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

try:
    from main import api_analyze_stock, generate_chart_data
    print("✅ Enhanced analysis system loaded successfully")
except ImportError as e:
    print(f"Warning: Could not import enhanced analysis: {e}")
    print("Analysis system not available")
    api_analyze_stock = None
    generate_chart_data = None

app = FastAPI(
    title="Enhanced Financial Analyst API",
    description="Multi-Agent Stock Analysis System with Technical, Fundamental, and Risk Analysis",
    version="2.0.0"
)

# Configure CORS for React frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:5173", "http://localhost:5174", "http://localhost:5175", "http://127.0.0.1:3000", "http://127.0.0.1:5173", "http://127.0.0.1:5174", "http://127.0.0.1:5175"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class StockAnalysisRequest(BaseModel):
    symbol: str
    analysis_type: str = "comprehensive"

class StockAnalysisResponse(BaseModel):
    success: bool
    stock_symbol: str
    analysis_timestamp: str
    comprehensive_report: Optional[str] = None
    chart_data: Optional[dict] = None
    analysis_type: str
    agents_used: Optional[list] = None
    error: Optional[str] = None

@app.get("/")
async def root():
    return {
        "message": "Enhanced Financial Analyst API", 
        "version": "2.0.0",
        "features": [
            "Multi-Agent Analysis System",
            "Company Research & Peer Comparison", 
            "Technical Analysis (RSI, MACD, Moving Averages)",
            "Fundamental Analysis (Financial Statements, Ratios)",
            "Risk Assessment (Volatility, Scenarios)",
            "Interactive Chart Generation",
            "Excel Export Capability"
        ],
        "endpoints": [
            "/analyze-stock",
            "/chart-data/{symbol}",
            "/health"
        ]
    }

@app.post("/analyze-stock", response_model=StockAnalysisResponse)
async def analyze_stock(request: StockAnalysisRequest):
    """
    Comprehensive stock analysis using multi-agent system
    """
    try:
        if not request.symbol or len(request.symbol.strip()) == 0:
            raise HTTPException(status_code=400, detail="Stock symbol is required")
        
        symbol = request.symbol.upper().strip()
        
        print(f"🚀 API Request: Analyzing {symbol} with {request.analysis_type} analysis")
        
        # Use enhanced analysis if available
        if api_analyze_stock:
            result = api_analyze_stock(symbol)
            
            return StockAnalysisResponse(
                success=result.get("success", False),
                stock_symbol=symbol,
                analysis_timestamp=result.get("analysis_timestamp", datetime.now().isoformat()),
                comprehensive_report=result.get("comprehensive_report", ""),
                chart_data=result.get("chart_data", {}),
                analysis_type=result.get("analysis_type", "enhanced_multi_agent"),
                agents_used=result.get("agents_used", []),
                error=result.get("error")
            )
        else:
            # Fallback to basic analysis
            return StockAnalysisResponse(
                success=False,
                stock_symbol=symbol,
                analysis_timestamp=datetime.now().isoformat(),
                analysis_type="basic",
                error="Enhanced analysis not available. Please check dependencies."
            )
            
    except Exception as e:
        print(f"❌ API Error: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Analysis failed: {str(e)}")

@app.get("/chart-data/{symbol}")
async def get_chart_data(symbol: str, chart_type: str = "comprehensive"):
    """
    Get chart data for React frontend visualization
    """
    try:
        if not symbol or len(symbol.strip()) == 0:
            raise HTTPException(status_code=400, detail="Stock symbol is required")
        
        symbol = symbol.upper().strip()
        
        print(f"📊 API Request: Generating chart data for {symbol}")
        
        try:
            chart_data = generate_chart_data(symbol)
            
            if "error" in chart_data:
                raise HTTPException(status_code=500, detail=chart_data["error"])
            
            return {
                "success": True,
                "symbol": symbol,
                "chart_data": chart_data,
                "generated_at": datetime.now().isoformat()
            }
            
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"Chart generation failed: {str(e)}")
            
    except Exception as e:
        print(f"❌ Chart API Error: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Chart data request failed: {str(e)}")

@app.get("/health")
async def health_check():
    """
    Health check endpoint
    """
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "version": "2.0.0",
        "enhanced_analysis_available": api_analyze_stock is not None
    }

@app.get("/features")
async def get_features():
    """
    Get available features and analysis capabilities
    """
    return {
        "analysis_types": [
            "comprehensive",
            "technical", 
            "fundamental",
            "company_research",
            "risk_assessment"
        ],
        "technical_indicators": [
            "RSI (14-period)",
            "MACD (12,26,9)",
            "SMA (20, 50, 200)",
            "Bollinger Bands",
            "Volume Analysis"
        ],
        "fundamental_metrics": [
            "P/E Ratio",
            "P/B Ratio", 
            "ROE",
            "ROA",
            "Debt-to-Equity",
            "Current Ratio",
            "Revenue Growth",
            "Profit Margins"
        ],
        "risk_metrics": [
            "Beta",
            "Volatility",
            "VaR",
            "Maximum Drawdown",
            "Sharpe Ratio"
        ],
        "chart_types": [
            "price_history",
            "technical_indicators", 
            "volume_analysis",
            "comprehensive"
        ]
    }

if __name__ == "__main__":
    import uvicorn
    print("🚀 Starting Enhanced Financial Analyst API Server...")
    print("📊 Multi-Agent Analysis System Ready")
    print("🌐 API Documentation: http://localhost:8000/docs")
    print("❤️ Health Check: http://localhost:8000/health")
    
    uvicorn.run(
        "api_server_enhanced:app", 
        host="127.0.0.1", 
        port=8000, 
        reload=True,
        log_level="info"
    )