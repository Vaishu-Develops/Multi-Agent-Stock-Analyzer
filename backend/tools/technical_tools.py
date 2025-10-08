import yfinance as yf
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from crewai.tools import BaseTool
from pydantic import BaseModel, Field, ConfigDict
from ta.momentum import RSIIndicator
from ta.trend import MACD
from ta.volatility import BollingerBands
import json

class TechnicalAnalysisInput(BaseModel):
    symbol: str = Field(..., description="Stock symbol (e.g., 'AAPL')")
    period: str = Field(default="1y", description="Time period for analysis")

class TechnicalAnalysisTool(BaseTool):
    name: str = "technical_analysis_tool"
    description: str = "Performs comprehensive technical analysis with RSI, MACD, Moving Averages, and trend analysis"
    args_schema: type[BaseModel] = TechnicalAnalysisInput
    model_config = ConfigDict(arbitrary_types_allowed=True)

    def _run(self, symbol: str, period: str = "1y") -> str:
        try:
            print(f"📈 Fetching real-time technical data for {symbol}...")
            print(f"⏱️ Fetching technical data with timeout handling...")
            
            # Use threading timeout for Windows compatibility
            import threading
            
            result = {}
            exception_holder = {}
            
            def fetch_technical_data():
                try:
                    ticker = yf.Ticker(symbol)
                    
                    # Get extended historical data (13+ months)
                    end_date = datetime.now()
                    start_date = end_date - timedelta(days=395)  # ~13 months
                    
                    hist = ticker.history(start=start_date, end=end_date, interval="1d")
                    
                    if hist.empty:
                        raise Exception(f"No historical data available for {symbol}")
                    
                    result['hist'] = hist
                    print(f"✅ Successfully fetched technical data for {symbol} ({len(hist)} days)")
                    
                except Exception as e:
                    exception_holder['error'] = e
            
            # Run with timeout
            thread = threading.Thread(target=fetch_technical_data)
            thread.start()
            thread.join(timeout=90)  # 90 second timeout
            
            if thread.is_alive():
                print(f"❌ Timeout fetching technical data for {symbol}")
                raise Exception(f"Timeout fetching technical data for {symbol}")
            
            if 'error' in exception_holder:
                raise exception_holder['error']
            
            if 'hist' not in result:
                raise Exception(f"Failed to fetch technical data for {symbol}")
            
            hist = result['hist']
            
            # Calculate Moving Averages
            hist['SMA_20'] = hist['Close'].rolling(window=20).mean()
            hist['SMA_50'] = hist['Close'].rolling(window=50).mean()
            hist['SMA_200'] = hist['Close'].rolling(window=200).mean()
            
            # Calculate RSI
            rsi_indicator = RSIIndicator(close=hist['Close'])
            hist['RSI'] = rsi_indicator.rsi()
            
            # Calculate MACD
            macd_indicator = MACD(close=hist['Close'])
            hist['MACD'] = macd_indicator.macd()
            hist['MACD_Signal'] = macd_indicator.macd_signal()
            hist['MACD_Histogram'] = macd_indicator.macd_diff()
            
            # Calculate Bollinger Bands
            bb_indicator = BollingerBands(close=hist['Close'])
            hist['BB_Upper'] = bb_indicator.bollinger_hband()
            hist['BB_Lower'] = bb_indicator.bollinger_lband()
            hist['BB_Middle'] = bb_indicator.bollinger_mavg()
            
            # Get current values
            current_price = hist['Close'].iloc[-1]
            current_rsi = hist['RSI'].iloc[-1]
            current_macd = hist['MACD'].iloc[-1]
            current_signal = hist['MACD_Signal'].iloc[-1]
            current_histogram = hist['MACD_Histogram'].iloc[-1]
            
            sma_20 = hist['SMA_20'].iloc[-1]
            sma_50 = hist['SMA_50'].iloc[-1]
            sma_200 = hist['SMA_200'].iloc[-1]
            
            # Trend Analysis
            if current_price > sma_20 > sma_50 > sma_200:
                trend = "Strong Uptrend"
                trend_strength = "Very Bullish"
            elif current_price > sma_50 > sma_200:
                trend = "Uptrend"
                trend_strength = "Bullish"
            elif current_price < sma_20 < sma_50 < sma_200:
                trend = "Strong Downtrend"
                trend_strength = "Very Bearish"
            elif current_price < sma_50:
                trend = "Downtrend"
                trend_strength = "Bearish"
            else:
                trend = "Sideways/Mixed"
                trend_strength = "Neutral"
            
            # RSI Interpretation
            if current_rsi > 70:
                rsi_signal = "Overbought - Potential Sell Signal"
            elif current_rsi < 30:
                rsi_signal = "Oversold - Potential Buy Signal"
            else:
                rsi_signal = "Neutral Zone"
            
            # MACD Interpretation
            if current_macd > current_signal:
                macd_signal = "Bullish - MACD above Signal Line"
            else:
                macd_signal = "Bearish - MACD below Signal Line"
            
            # Support and Resistance Levels
            recent_high = hist['High'].tail(20).max()
            recent_low = hist['Low'].tail(20).min()
            volume_avg = hist['Volume'].tail(20).mean()
            current_volume = hist['Volume'].iloc[-1]
            volume_ratio = (current_volume / volume_avg) if volume_avg > 0 else 0
            
            # Volatility
            returns = hist['Close'].pct_change().dropna()
            volatility = returns.std() * np.sqrt(252)  # Annualized volatility
            
            analysis_data = {
                "symbol": symbol,
                "analysis_date": datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                "current_price": round(current_price, 2),
                "trend": {
                    "direction": trend,
                    "strength": trend_strength
                },
                "moving_averages": {
                    "sma_20": round(sma_20, 2),
                    "sma_50": round(sma_50, 2),
                    "sma_200": round(sma_200, 2),
                    "price_vs_sma20": round(((current_price / sma_20 - 1) * 100), 2),
                    "price_vs_sma50": round(((current_price / sma_50 - 1) * 100), 2),
                    "price_vs_sma200": round(((current_price / sma_200 - 1) * 100), 2)
                },
                "momentum_indicators": {
                    "rsi": round(current_rsi, 2),
                    "rsi_signal": rsi_signal,
                    "macd": round(current_macd, 4),
                    "macd_signal": round(current_signal, 4),
                    "macd_histogram": round(current_histogram, 4),
                    "macd_interpretation": macd_signal
                },
                "key_levels": {
                    "recent_high_20d": round(recent_high, 2),
                    "recent_low_20d": round(recent_low, 2),
                    "resistance": round(recent_high, 2),
                    "support": round(recent_low, 2)
                },
                "volume_analysis": {
                    "current_volume": int(current_volume),
                    "avg_volume_20d": int(volume_avg),
                    "volume_ratio": round(volume_ratio, 2),
                    "volume_signal": "High" if volume_ratio > 1.5 else "Normal" if volume_ratio > 0.8 else "Low"
                },
                "risk_metrics": {
                    "volatility_annual": round(volatility * 100, 2),
                    "volatility_signal": "High" if volatility > 0.4 else "Moderate" if volatility > 0.2 else "Low"
                },
                "bollinger_bands": {
                    "upper": round(hist['BB_Upper'].iloc[-1], 2),
                    "middle": round(hist['BB_Middle'].iloc[-1], 2),
                    "lower": round(hist['BB_Lower'].iloc[-1], 2),
                    "position": "Upper Band" if current_price > hist['BB_Upper'].iloc[-1] else "Lower Band" if current_price < hist['BB_Lower'].iloc[-1] else "Middle Range"
                }
            }
            
            return json.dumps(analysis_data, indent=2)
            
        except Exception as e:
            return f"Error in technical analysis for {symbol}: {str(e)}"