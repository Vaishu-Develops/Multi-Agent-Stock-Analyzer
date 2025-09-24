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
            stock = yf.Ticker(symbol)
            info = stock.info
            hist = stock.history(period="3y")
            
            if hist.empty:
                raise ValueError("No historical data found")
            
            latest_data = hist.iloc[-1]
            
            response = {
                "company": info.get("longName", "N/A"),
                "latest_price": latest_data["Close"],
                "latest_date": latest_data.name.strftime('%Y-%m-%d'),
                "52_week_high": info.get("fiftyTwoWeekHigh", "N/A"),
                "52_week_low": info.get("fiftyTwoWeekLow", "N/A"),
                "market_cap": info.get("marketCap", "N/A"),
                "pe_ratio": info.get("trailingPE", "N/A"),
                "rating": info.get("recommendationKey", "N/A")
            }
            return json.dumps(response, indent=2)
        except Exception as e:
            return f"Error: {str(e)}"