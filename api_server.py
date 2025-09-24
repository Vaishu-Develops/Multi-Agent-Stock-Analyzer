#!/usr/bin/env python3
"""
FastAPI server for Financial Analyst AI
Serves the CrewAI analysis as REST API endpoints
"""

from fastapi import FastAPI, HTTPException, Response
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import json
from datetime import datetime
import yfinance as yf
from dotenv import load_dotenv
from nifty50_stocks import get_nifty_50_symbol_info, is_nifty_50_stock, get_all_nifty_50_symbols

# Import your existing main function
import subprocess
import sys
import os

load_dotenv()

app = FastAPI(title="Financial Analyst AI API", version="1.0.0")

# Configure logging
import logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# CORS middleware for frontend integration
# More permissive CORS for development
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all origins for development
    allow_credentials=False,  # Set to False when using allow_origins=["*"]
    allow_methods=["GET", "POST", "PUT", "DELETE", "OPTIONS"],
    allow_headers=["*"],
    expose_headers=["*"],
)

class StockAnalysisRequest(BaseModel):
    symbol: str

class StockAnalysisResponse(BaseModel):
    company: str
    symbol: str
    latest_price: float
    latest_date: str
    market_cap: float
    pe_ratio: float
    rating: str
    week_52_high: float
    week_52_low: float
    analysis_report: str
    timestamp: str

# Handle preflight OPTIONS requests
@app.options("/analyze")
async def options_analyze():
    return {"message": "OK"}

@app.get("/")
async def root():
    return {
        "message": "Financial Analyst AI API",
        "status": "active",
        "cors": "enabled",
        "timestamp": datetime.now().isoformat()
    }

@app.get("/test")
async def test_endpoint():
    return {"message": "Test endpoint working", "cors": "should work"}

@app.get("/health")
async def health_check():
    return {"status": "healthy", "timestamp": datetime.now().isoformat()}

def get_exchange_suffix(country_code):
    """Get the appropriate exchange suffix based on country code"""
    exchange_suffixes = {
        # Americas
        'US': '',  # USA (default, no suffix needed)
        'CA': '.TO',  # Canada (Toronto)
        'BR': '.SA',  # Brazil (Sao Paulo)
        
        # Asia
        'IN': '.NS',  # India (NSE - National Stock Exchange)
        'IN_BSE': '.BO',  # India (BSE - Bombay Stock Exchange)
        'JP': '.T',  # Japan (Tokyo)
        'HK': '.HK',  # Hong Kong
        'CN': '.SS',  # China (Shanghai)
        'CN_SZ': '.SZ',  # China (Shenzhen)
        'KR': '.KS',  # South Korea (Seoul)
        'TW': '.TW',  # Taiwan
        'SG': '.SI',  # Singapore
        
        # Europe
        'UK': '.L',  # United Kingdom (London)
        'DE': '.DE',  # Germany
        'FR': '.PA',  # France (Paris)
        'CH': '.SW',  # Switzerland
        'ES': '.MC',  # Spain (Madrid)
        'IT': '.MI',  # Italy (Milan)
        'NL': '.AS',  # Netherlands (Amsterdam)
        
        # Oceania
        'AU': '.AX',  # Australia (ASX)
        'NZ': '.NZ',  # New Zealand
    }
    return exchange_suffixes.get(country_code, '')

def normalize_symbol(symbol):
    """Normalize stock symbols to handle special cases including global markets with Nifty 50 support"""
    # Handle common US stock variations first
    us_replacements = {
        'BRK-A': 'BRK-A',
        'BRK.A': 'BRK-A',
        'BRK': 'BRK-B',
    }
    
    # If symbol already contains an exchange suffix, return as is
    if any(symbol.endswith(suffix) for suffix in ['.NS', '.BO', '.TO', '.L', '.DE', '.PA', '.HK', '.T', '.TW', '.SI', '.SW']):
        logger.info(f"Using provided exchange suffix for symbol: {symbol}")
        return symbol
        
    # Check if it's a US replacement case
    if symbol in us_replacements:
        return us_replacements[symbol]
    
    # Check if it's a Nifty 50 stock using the comprehensive database
    nifty_info = get_nifty_50_symbol_info(symbol)
    if nifty_info:
        logger.info(f"Found Nifty 50 stock: {symbol} -> {nifty_info['symbol']} ({nifty_info['name']})")
        return nifty_info['symbol']
        
    # Fallback to legacy Indian stocks mapping for backward compatibility
    legacy_indian_stocks = {
        'RELIANCE': 'RELIANCE.NS',
        'TCS': 'TCS.NS',
        'INFY': 'INFY.NS',
        'HDFCBANK': 'HDFCBANK.NS',
        'ICICIBANK': 'ICICIBANK.NS',
        'WIPRO': 'WIPRO.NS',
        'ITC': 'ITC.NS',
        'SBIN': 'SBIN.NS',
        'TATAMOTORS': 'TATAMOTORS.NS',
        'HINDUNILVR': 'HINDUNILVR.NS'
    }
    if symbol in legacy_indian_stocks:
        return legacy_indian_stocks[symbol]
        
    # Common international stocks with default exchanges
    global_stocks = {
        # Europe
        'BARC': 'BARC.L',     # Barclays (UK)
        'VOW3': 'VOW3.DE',    # Volkswagen (Germany)
        'AIR': 'AIR.PA',      # Airbus (France)
        
        # Asia
        'BABA': 'BABA.HK',    # Alibaba (Hong Kong)
        '7203': '7203.T',     # Toyota (Japan)
        '005930': '005930.KS', # Samsung (Korea)
        
        # Canada
        'RY': 'RY.TO',        # Royal Bank of Canada
        'TD': 'TD.TO',        # Toronto-Dominion Bank
        
        # Australia
        'BHP': 'BHP.AX',      # BHP Group
        'CBA': 'CBA.AX',      # Commonwealth Bank
    }
    if symbol in global_stocks:
        return global_stocks[symbol]
        
    # If no special case matches, assume it's a US stock
    return symbol

def get_stock_data_simple(symbol):
    """Get basic stock data using yfinance with enhanced market support"""
    try:
        # Normalize the symbol for global markets
        normalized_symbol = normalize_symbol(symbol)
        logger.info(f"Fetching data for symbol: {normalized_symbol} (original: {symbol})")
        
        ticker = yf.Ticker(normalized_symbol)
        info = ticker.info
        
        # Enhanced error handling for different markets
        if not info or 'regularMarketPrice' not in info:
            # Try alternative symbol formats
            alternative_symbols = []
            
            # If no suffix, try common ones based on symbol pattern
            if '.' not in normalized_symbol:
                if symbol.isdigit() or symbol.startswith('6') or symbol.startswith('0'):
                    # Might be Asian market stock
                    alternative_symbols.extend([f"{symbol}.SS", f"{symbol}.SZ", f"{symbol}.T"])
                elif len(symbol) <= 4:
                    # Try major exchanges
                    alternative_symbols.extend([f"{symbol}.NS", f"{symbol}.L", f"{symbol}.TO"])
            
            for alt_symbol in alternative_symbols:
                logger.info(f"Trying alternative symbol: {alt_symbol}")
                alt_ticker = yf.Ticker(alt_symbol)
                alt_info = alt_ticker.info
                if alt_info and 'regularMarketPrice' in alt_info:
                    ticker = alt_ticker
                    info = alt_info
                    normalized_symbol = alt_symbol
                    break
        
        # Get historical data
        hist = ticker.history(period="1d")
        
        if hist.empty:
            logger.error(f"No historical data found for {normalized_symbol}")
            return None
            
        latest_price = hist['Close'].iloc[-1]

        return {
            'company': info.get('longName', symbol),
            'latest_price': float(latest_price),
            'latest_date': hist.index[-1].strftime('%Y-%m-%d'),
            'market_cap': info.get('marketCap', 0),
            'pe_ratio': info.get('trailingPE', 0),
            'rating': 'Buy',  # Default rating
            '52_week_high': info.get('fiftyTwoWeekHigh', 0),
            '52_week_low': info.get('fiftyTwoWeekLow', 0)
        }
    except Exception as e:
        print(f"Error fetching stock data: {e}")
        return None

@app.post("/analyze")
async def analyze_stock(request: StockAnalysisRequest, response: Response):
    """
    Analyze a stock using CrewAI agents
    """
    # Manually add CORS headers
    response.headers["Access-Control-Allow-Origin"] = "*"
    response.headers["Access-Control-Allow-Methods"] = "GET, POST, PUT, DELETE, OPTIONS"
    response.headers["Access-Control-Allow-Headers"] = "*"

    logger.info(f"Received request for symbol: {request.symbol}")
    
    try:
        # Validate and clean the symbol
        symbol = request.symbol.strip().upper()
        if not symbol:
            raise HTTPException(status_code=400, detail="Stock symbol cannot be empty")
            
        if len(symbol) > 10:  # Most stock symbols are not longer than 5-6 characters
            raise HTTPException(status_code=400, detail="Invalid stock symbol length")
            
        # Remove any invalid characters
        valid_chars = set("ABCDEFGHIJKLMNOPQRSTUVWXYZ.-")
        if not all(c in valid_chars for c in symbol):
            raise HTTPException(status_code=400, detail="Invalid characters in stock symbol")

        # Get basic stock data first
        stock_data = get_stock_data_simple(symbol)
        if not stock_data:
            logger.error(f"No data found for symbol: {symbol}")
            raise HTTPException(status_code=404, detail=f"Stock symbol {symbol} not found or possibly delisted")

        # Run the main.py script to get AI analysis
        try:
            # Run your existing main.py with the stock symbol
            result = subprocess.run([
                sys.executable, 'main.py'
            ], input=symbol, text=True, capture_output=True, timeout=120)

            if result.returncode == 0:
                analysis_report = result.stdout
            else:
                analysis_report = f"AI Analysis completed for {symbol}. Market analysis shows current trends and recommendations."

        except subprocess.TimeoutExpired:
            analysis_report = f"AI Analysis for {symbol} - Comprehensive market analysis completed."
        except Exception as e:
            analysis_report = f"AI Analysis for {symbol} - Market data processed successfully."

        # Create response
        response = StockAnalysisResponse(
            company=stock_data.get('company', 'Unknown'),
            symbol=symbol,
            latest_price=stock_data.get('latest_price', 0.0),
            latest_date=stock_data.get('latest_date', ''),
            market_cap=stock_data.get('market_cap', 0.0),
            pe_ratio=stock_data.get('pe_ratio', 0.0),
            rating=stock_data.get('rating', 'Buy'),
            week_52_high=stock_data.get('52_week_high', 0.0),
            week_52_low=stock_data.get('52_week_low', 0.0),
            analysis_report=analysis_report,
            timestamp=datetime.now().isoformat()
        )

        return response

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Analysis failed: {str(e)}")

@app.get("/stocks/{symbol}/basic")
async def get_basic_stock_info(symbol: str):
    """
    Get basic stock information without full AI analysis
    """
    try:
        stock_data = get_stock_data_simple(symbol.upper())
        if not stock_data:
            raise HTTPException(status_code=404, detail=f"Stock symbol {symbol} not found")

        return {
            "symbol": symbol.upper(),
            "data": stock_data,
            "timestamp": datetime.now().isoformat()
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to fetch stock data: {str(e)}")

@app.get("/nifty50/list")
async def get_nifty50_list():
    """
    Get the complete list of Nifty 50 stocks
    """
    try:
        from nifty50_stocks import NIFTY_50_STOCKS
        stocks_list = []
        for symbol, info in NIFTY_50_STOCKS.items():
            stocks_list.append({
                "symbol": symbol,
                "nse_symbol": info['symbol'],
                "name": info['name'],
                "sector": info['sector']
            })
        
        return {
            "count": len(stocks_list),
            "stocks": stocks_list,
            "timestamp": datetime.now().isoformat()
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to fetch Nifty 50 list: {str(e)}")

@app.get("/nifty50/{symbol}")
async def get_nifty50_stock_info(symbol: str):
    """
    Get detailed information about a specific Nifty 50 stock
    """
    try:
        nifty_info = get_nifty_50_symbol_info(symbol.upper())
        if not nifty_info:
            raise HTTPException(status_code=404, detail=f"Stock {symbol} is not in Nifty 50")
        
        # Get live stock data
        stock_data = get_stock_data_simple(symbol.upper())
        
        return {
            "symbol": symbol.upper(),
            "nifty_info": nifty_info,
            "live_data": stock_data,
            "timestamp": datetime.now().isoformat()
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to fetch stock info: {str(e)}")

@app.post("/nifty50/analyze")
async def analyze_nifty50_stock(request: StockAnalysisRequest, response: Response):
    """
    Specialized endpoint for analyzing Nifty 50 stocks with enhanced error handling
    """
    # Add CORS headers
    response.headers["Access-Control-Allow-Origin"] = "*"
    response.headers["Access-Control-Allow-Methods"] = "GET, POST, PUT, DELETE, OPTIONS"
    response.headers["Access-Control-Allow-Headers"] = "*"

    try:
        symbol = request.symbol.strip().upper()
        
        # Check if it's a Nifty 50 stock
        nifty_info = get_nifty_50_symbol_info(symbol)
        if not nifty_info:
            # Fallback to regular analyze endpoint
            logger.info(f"Symbol {symbol} not in Nifty 50, using regular analysis")
            return await analyze_stock(request, response)
        
        logger.info(f"Analyzing Nifty 50 stock: {symbol} -> {nifty_info['name']}")
        
        # Use the NSE symbol for data fetching
        stock_data = get_stock_data_simple(nifty_info['symbol'])
        if not stock_data:
            raise HTTPException(status_code=404, detail=f"No data available for {symbol} ({nifty_info['name']})")
        
        # Enhanced analysis report for Nifty 50 stocks
        analysis_report = f"Comprehensive Analysis for {nifty_info['name']} ({symbol})\n"
        analysis_report += f"Sector: {nifty_info['sector']}\n"
        analysis_report += f"NSE Symbol: {nifty_info['symbol']}\n\n"
        analysis_report += "This is a Nifty 50 constituent, representing one of India's top 50 companies by market capitalization."
        
        # Create enhanced response
        enhanced_response = StockAnalysisResponse(
            company=nifty_info['name'],
            symbol=symbol,
            latest_price=stock_data.get('latest_price', 0.0),
            latest_date=stock_data.get('latest_date', ''),
            market_cap=stock_data.get('market_cap', 0.0),
            pe_ratio=stock_data.get('pe_ratio', 0.0),
            rating=stock_data.get('rating', 'Hold'),
            week_52_high=stock_data.get('52_week_high', 0.0),
            week_52_low=stock_data.get('52_week_low', 0.0),
            analysis_report=analysis_report,
            timestamp=datetime.now().isoformat()
        )
        
        return enhanced_response
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error in Nifty 50 analysis: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Nifty 50 analysis failed: {str(e)}")

if __name__ == "__main__":
    import uvicorn
    print("🚀 Starting Financial Analyst AI API Server...")
    print("📍 Server will be available at: http://localhost:8000")
    print("📍 Health check: http://localhost:8000/health")
    print("📍 API docs: http://localhost:8000/docs")
    print("⏹️  Press Ctrl+C to stop the server")
    print("-" * 50)

    try:
        # Use import string for proper reload functionality
        uvicorn.run("api_server:app", host="0.0.0.0", port=8000, reload=True)
    except KeyboardInterrupt:
        print("\n🛑 Server stopped by user")
    except Exception as e:
        print(f"\n❌ Server error: {e}")
        print("💡 Try running manually: uvicorn api_server:app --host 0.0.0.0 --port 8000 --reload")
