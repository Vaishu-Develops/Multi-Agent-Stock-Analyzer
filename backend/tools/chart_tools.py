import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import pandas as pd
import json
from crewai.tools import BaseTool
from pydantic import BaseModel, Field, ConfigDict
import yfinance as yf
from datetime import datetime, timedelta

class ChartGenerationInput(BaseModel):
    symbol: str = Field(..., description="Stock symbol (e.g., 'AAPL')")
    chart_type: str = Field(default="comprehensive", description="Type of chart: comprehensive, price, technical, volume")

class ChartGenerationTool(BaseTool):
    name: str = "chart_generation_tool"
    description: str = "Generates interactive chart data for React frontend visualization"
    args_schema: type[BaseModel] = ChartGenerationInput
    model_config = ConfigDict(arbitrary_types_allowed=True)

    def _run(self, symbol: str, chart_type: str = "comprehensive") -> str:
        try:
            ticker = yf.Ticker(symbol)
            
            # Get historical data
            end_date = datetime.now()
            start_date = end_date - timedelta(days=365)
            hist = ticker.history(start=start_date, end=end_date, interval="1d")
            
            if hist.empty:
                return f"No historical data available for {symbol}"

            # Prepare data for frontend
            chart_data = {
                "symbol": symbol,
                "generated_at": datetime.now().isoformat(),
                "chart_type": chart_type,
                "data": {}
            }

            if chart_type == "comprehensive" or chart_type == "price":
                # Price data
                price_data = []
                for date, row in hist.iterrows():
                    price_data.append({
                        "date": date.strftime('%Y-%m-%d'),
                        "open": round(row['Open'], 2),
                        "high": round(row['High'], 2),
                        "low": round(row['Low'], 2),
                        "close": round(row['Close'], 2),
                        "volume": int(row['Volume'])
                    })
                chart_data["data"]["price_history"] = price_data

            if chart_type == "comprehensive" or chart_type == "technical":
                # Technical indicators data
                from ta.momentum import RSIIndicator
                from ta.trend import MACD
                
                # Calculate indicators
                rsi = RSIIndicator(close=hist['Close'])
                macd = MACD(close=hist['Close'])
                
                hist['RSI'] = rsi.rsi()
                hist['MACD'] = macd.macd()
                hist['MACD_Signal'] = macd.macd_signal()
                hist['MACD_Histogram'] = macd.macd_diff()
                hist['SMA_20'] = hist['Close'].rolling(20).mean()
                hist['SMA_50'] = hist['Close'].rolling(50).mean()
                hist['SMA_200'] = hist['Close'].rolling(200).mean()
                
                technical_data = []
                for date, row in hist.iterrows():
                    technical_data.append({
                        "date": date.strftime('%Y-%m-%d'),
                        "rsi": round(row.get('RSI', 0), 2) if pd.notna(row.get('RSI', 0)) else None,
                        "macd": round(row.get('MACD', 0), 4) if pd.notna(row.get('MACD', 0)) else None,
                        "macd_signal": round(row.get('MACD_Signal', 0), 4) if pd.notna(row.get('MACD_Signal', 0)) else None,
                        "macd_histogram": round(row.get('MACD_Histogram', 0), 4) if pd.notna(row.get('MACD_Histogram', 0)) else None,
                        "sma_20": round(row.get('SMA_20', 0), 2) if pd.notna(row.get('SMA_20', 0)) else None,
                        "sma_50": round(row.get('SMA_50', 0), 2) if pd.notna(row.get('SMA_50', 0)) else None,
                        "sma_200": round(row.get('SMA_200', 0), 2) if pd.notna(row.get('SMA_200', 0)) else None
                    })
                chart_data["data"]["technical_indicators"] = technical_data

            if chart_type == "comprehensive" or chart_type == "volume":
                # Volume analysis
                volume_data = []
                volume_sma = hist['Volume'].rolling(20).mean()
                for date, row in hist.iterrows():
                    volume_data.append({
                        "date": date.strftime('%Y-%m-%d'),
                        "volume": int(row['Volume']),
                        "volume_sma": int(volume_sma.loc[date]) if pd.notna(volume_sma.loc[date]) else None,
                        "price": round(row['Close'], 2)
                    })
                chart_data["data"]["volume_analysis"] = volume_data

            # Add summary statistics
            current_price = hist['Close'].iloc[-1]
            price_change = current_price - hist['Close'].iloc[-2]
            price_change_pct = (price_change / hist['Close'].iloc[-2]) * 100
            
            chart_data["summary"] = {
                "current_price": round(current_price, 2),
                "price_change": round(price_change, 2),
                "price_change_percent": round(price_change_pct, 2),
                "high_52w": round(hist['High'].max(), 2),
                "low_52w": round(hist['Low'].min(), 2),
                "volume_avg": int(hist['Volume'].tail(20).mean()),
                "volatility": round(hist['Close'].pct_change().std() * (252**0.5) * 100, 2)
            }

            # Chart configuration for React
            chart_data["chart_config"] = {
                "height": 600,
                "responsive": True,
                "colors": {
                    "primary": "#3B82F6",
                    "secondary": "#10B981", 
                    "accent": "#F59E0B",
                    "danger": "#EF4444",
                    "success": "#22C55E"
                },
                "themes": {
                    "light": {
                        "background": "#FFFFFF",
                        "grid": "#F3F4F6",
                        "text": "#1F2937"
                    },
                    "dark": {
                        "background": "#1F2937",
                        "grid": "#374151",
                        "text": "#F9FAFB"
                    }
                }
            }

            return json.dumps(chart_data, indent=2, default=str)
            
        except Exception as e:
            return f"Error generating chart data for {symbol}: {str(e)}"