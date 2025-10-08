#!/usr/bin/env python3
"""
Real-Time Financial Analysis Server
Extended timeouts for comprehensive real-time data only
No cached/fallback data - live market data only
"""

from fastapi import FastAPI, HTTPException, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import json
import time
from datetime import datetime
import logging
from typing import Optional
import uvicorn
import sys
import os

# Add backend directory to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'backend'))

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="Real-Time Financial Analysis API", 
    description="Extended timeouts for comprehensive real-time analysis only",
    version="3.0.0"
)

# Enhanced CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Import CrewAI system (enhanced version only)
try:
    from backend.main import api_analyze_stock, generate_chart_data
    CREWAI_AVAILABLE = True
    logger.info("✅ CrewAI enhanced analysis system loaded")
except ImportError as e:
    CREWAI_AVAILABLE = False
    logger.warning(f"⚠️ CrewAI system not available: {e}")

class StockAnalysisRequest(BaseModel):
    symbol: str
    analysis_type: str = "comprehensive"  # Only comprehensive real-time analysis

class RealTimeResponse(BaseModel):
    symbol: str
    status: str
    timestamp: str
    analysis_duration: float
    comprehensive_report: str
    latest_price: float
    stock_symbol: str
    analysis_type: str
    data_source: str  # "real_time_api"

# Extended timeouts for real-time data
EXTENDED_TIMEOUTS = {
    "company_analysis": 120,  # 2 minutes
    "technical_analysis": 90,   # 1.5 minutes
    "financial_analysis": 90,   # 1.5 minutes
    "total_analysis": 300       # 5 minutes total
}

@app.get("/")
async def root():
    return {
        "message": "Real-Time Financial Analysis API v3.0",
        "status": "operational",
        "mode": "real_time_only",
        "features": [
            "Real-time market data via YFinance",
            "Extended timeouts for comprehensive data",
            "CrewAI 5-agent analysis system", 
            "No cached/fallback data - live only"
        ],
        "timeouts": EXTENDED_TIMEOUTS,
        "crewai_available": CREWAI_AVAILABLE,
        "timestamp": datetime.now().isoformat()
    }

@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "crewai_system": "available" if CREWAI_AVAILABLE else "unavailable",
        "mode": "real_time_analysis_only",
        "extended_timeouts": EXTENDED_TIMEOUTS
    }

@app.post("/analyze-stock")
async def real_time_analyze_stock(request: StockAnalysisRequest, background_tasks: BackgroundTasks):
    """
    Real-time stock analysis with extended timeouts
    Comprehensive CrewAI analysis using live market data only
    """
    start_time = time.time()
    symbol = request.symbol.upper()
    
    logger.info(f"🚀 Real-Time API Request: {symbol} (comprehensive analysis)")
    logger.info(f"⏱️ Extended timeout: {EXTENDED_TIMEOUTS['total_analysis']} seconds")
    
    try:
        if not CREWAI_AVAILABLE:
            raise HTTPException(
                status_code=503, 
                detail="CrewAI analysis system unavailable. Real-time analysis requires CrewAI system."
            )
        
        logger.info(f"🤖 Running comprehensive real-time CrewAI analysis for {symbol}")
        logger.info(f"📊 Using extended timeouts: Company({EXTENDED_TIMEOUTS['company_analysis']}s), Technical({EXTENDED_TIMEOUTS['technical_analysis']}s), Financial({EXTENDED_TIMEOUTS['financial_analysis']}s)")
        
        # Run CrewAI analysis with real-time data
        crewai_result = api_analyze_stock(symbol)
        
        if crewai_result.get("success"):
            analysis_duration = round(time.time() - start_time, 2)
            
            logger.info(f"✅ Real-time analysis completed for {symbol} in {analysis_duration}s")
            
            return RealTimeResponse(
                symbol=symbol,
                status="success",
                timestamp=datetime.now().isoformat(),
                analysis_duration=analysis_duration,
                comprehensive_report=crewai_result.get("comprehensive_report", ""),
                latest_price=crewai_result.get("latest_price", 0.0),
                stock_symbol=symbol,
                analysis_type="comprehensive_real_time",
                data_source="real_time_api"
            )
        else:
            error_msg = crewai_result.get("error", "Real-time analysis failed")
            logger.error(f"❌ Real-time analysis failed for {symbol}: {error_msg}")
            raise HTTPException(status_code=500, detail=f"Real-time analysis failed: {error_msg}")
            
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"❌ Unexpected error analyzing {symbol}: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Real-time analysis system error: {str(e)}")

@app.get("/features")
async def get_features():
    """Get real-time system capabilities"""
    return {
        "analysis_mode": {
            "type": "comprehensive_real_time_only",
            "description": "Full CrewAI multi-agent analysis with live market data",
            "timeout": f"{EXTENDED_TIMEOUTS['total_analysis']} seconds maximum",
            "data_source": "Live APIs only (YFinance, market data)"
        },
        "agents": [
            "Company Research Analyst (120s timeout)",
            "Technical Analysis Specialist (90s timeout)", 
            "Fundamental Analysis Expert (90s timeout)",
            "Risk Assessment Specialist",
            "Investment Report Synthesizer"
        ],
        "data_sources": {
            "real_time_only": [
                "YFinance API with extended timeout",
                "Live technical indicators",
                "Real-time financial ratios",
                "Current market data"
            ],
            "no_fallback": "System requires live data - no cached responses"
        },
        "timeouts": EXTENDED_TIMEOUTS,
        "system_status": {
            "crewai_available": CREWAI_AVAILABLE,
            "mode": "real_time_only",
            "api_version": "3.0.0"
        }
    }

@app.get("/timeouts")
async def get_timeout_info():
    """Get timeout configuration"""
    return {
        "extended_timeouts": EXTENDED_TIMEOUTS,
        "recommendations": {
            "patience": "Real-time analysis takes 1-5 minutes for comprehensive results",
            "quality": "Extended timeouts ensure high-quality real-time data",
            "reliability": "No fallback data - live market data only"
        },
        "typical_duration": {
            "simple_stocks": "30-60 seconds",
            "complex_analysis": "60-180 seconds", 
            "maximum_timeout": f"{EXTENDED_TIMEOUTS['total_analysis']} seconds"
        }
    }

if __name__ == "__main__":
    print("🚀 Starting Real-Time Financial Analysis Server...")
    print("⏱️ Extended Timeouts Enabled:")
    for key, value in EXTENDED_TIMEOUTS.items():
        print(f"   {key}: {value} seconds")
    print("📊 Real-time data only - no cached responses")
    print(f"🤖 CrewAI System: {'Available' if CREWAI_AVAILABLE else 'Unavailable'}")
    print("🌐 Live market data via YFinance with extended timeouts")
    
    uvicorn.run(
        app,
        host="127.0.0.1",
        port=8000,
        log_level="info",
        access_log=True
    )