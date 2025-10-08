import yfinance as yf
import json
from crewai.tools import BaseTool
from pydantic import BaseModel, Field, ConfigDict  # Added ConfigDict

# Define input schema
class StockInput(BaseModel):
    symbol: str = Field(..., description="Stock symbol (e.g., 'AAPL')")

# Custom tool to fetch stock data
class YFinanceStockTool(BaseTool):
    name: str = "stock_data_tool"
    description: str = "Fetches real-time stock market data."
    args_schema: type[BaseModel] = StockInput
    model_config = ConfigDict(arbitrary_types_allowed=True)  # Now properly imported

    def _run(self, symbol: str) -> str:
        try:
            print(f"💰 Fetching real-time financial data for {symbol}...")
            print(f"⏱️ Fetching data with timeout handling...")
            
            # Use threading timeout for Windows compatibility
            import threading
            import time
            
            result = {}
            exception_holder = {}
            
            def fetch_data():
                try:
                    stock = yf.Ticker(symbol)
                    info = stock.info
                    hist = stock.history(period="3y")
                    
                    if hist.empty:
                        raise ValueError(f"No historical data found for {symbol}")
                    
                    # Validate we got real data
                    if not info or len(info) < 5:
                        raise ValueError(f"Insufficient financial data for {symbol}")
                    
                    result['stock'] = stock
                    result['info'] = info
                    result['hist'] = hist
                    print(f"✅ Successfully fetched financial data for {symbol}")
                    
                except Exception as e:
                    exception_holder['error'] = e
            
            # Run with timeout
            thread = threading.Thread(target=fetch_data)
            thread.start()
            thread.join(timeout=90)  # 90 second timeout
            
            if thread.is_alive():
                print(f"❌ Timeout fetching data for {symbol}")
                raise Exception(f"Timeout fetching financial data for {symbol}")
            
            if 'error' in exception_holder:
                raise exception_holder['error']
            
            if 'stock' not in result:
                raise Exception(f"Failed to fetch data for {symbol}")
            
            stock = result['stock']
            info = result['info']
            hist = result['hist']
            
            latest_data = hist.iloc[-1]
            previous_data = hist.iloc[-2] if len(hist) > 1 else hist.iloc[-1]
            
            # Calculate price change percentage
            price_change_percent = 0.0
            try:
                if len(hist) > 1:
                    price_change = latest_data["Close"] - previous_data["Close"]
                    price_change_percent = (price_change / previous_data["Close"]) * 100
            except:
                price_change_percent = 0.0
            
            response = {
                "company": info.get("longName", "N/A"),
                "latest_price": latest_data["Close"],
                "latest_date": latest_data.name.strftime('%Y-%m-%d'),
                "52_week_high": info.get("fiftyTwoWeekHigh", "N/A"),
                "52_week_low": info.get("fiftyTwoWeekLow", "N/A"),
                "market_cap": info.get("marketCap", "N/A"),
                "pe_ratio": info.get("trailingPE", "N/A"),
                "price_change_percent": round(price_change_percent, 2),
                "rating": info.get("recommendationKey", "N/A")
            }
            return json.dumps(response, indent=2)
        except Exception as e:
            print(f"❌ Financial tool error for {symbol}: {str(e)}")
            raise Exception(f"Real-time financial analysis failed: {str(e)}")