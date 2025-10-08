import yfinance as yf
import pandas as pd
import json
from crewai.tools import BaseTool
from pydantic import BaseModel, Field, ConfigDict
from datetime import datetime
import requests
from requests.adapters import HTTPAdapter
from requests.packages.urllib3.util.retry import Retry

class CompanyAnalysisInput(BaseModel):
    symbol: str = Field(..., description="Stock symbol (e.g., 'AAPL')")

class CompanyAnalysisTool(BaseTool):
    name: str = "company_analysis_tool"
    description: str = "Fetches comprehensive company information, peer comparison, and industry analysis"
    args_schema: type[BaseModel] = CompanyAnalysisInput
    model_config = ConfigDict(arbitrary_types_allowed=True)

    def _setup_session(self):
        """Setup requests session with extended timeout and retry strategy"""
        session = requests.Session()
        retry_strategy = Retry(
            total=5,  # Increased retries
            backoff_factor=2,  # Longer backoff
            status_forcelist=[429, 500, 502, 503, 504],
        )
        adapter = HTTPAdapter(max_retries=retry_strategy)
        session.mount("http://", adapter)
        session.mount("https://", adapter)
        return session

    def _run(self, symbol: str) -> str:
        try:
            # Extended timeout for real-time data
            print(f"🔍 Fetching real-time company data for {symbol}...")
            print(f"⏱️ Extended timeout: 120 seconds for comprehensive data...")
            
            try:
                # Try to get real-time data with extended timeout
                ticker = yf.Ticker(symbol)
                
                # Set extended timeout (120 seconds)
                import signal
                def timeout_handler(signum, frame):
                    raise TimeoutError("Extended data fetch timeout")
                
                # Set 120 second timeout for real-time data
                signal.signal(signal.SIGALRM, timeout_handler)
                signal.alarm(120)  # 2 minutes timeout
                
                try:
                    info = ticker.info
                    signal.alarm(0)  # Cancel the alarm
                    print(f"✅ Successfully fetched real-time data for {symbol}")
                    
                    # Validate we got real data
                    if not info or len(info) < 5:
                        raise Exception("Insufficient data received from API")
                        
                except (TimeoutError, Exception) as e:
                    signal.alarm(0)  # Cancel the alarm
                    print(f"❌ Failed to fetch real-time data for {symbol}: {str(e)}")
                    raise Exception(f"Real-time data unavailable for {symbol}: {str(e)}")
                    
            except Exception as e:
                print(f"❌ Error fetching real-time data for {symbol}: {str(e)}")
                raise Exception(f"Real-time analysis failed for {symbol}: {str(e)}")
            
            # Get company profile
            company_profile = {
                "basic_info": {
                    "company_name": info.get("longName", "N/A"),
                    "short_name": info.get("shortName", "N/A"),
                    "symbol": symbol,
                    "sector": info.get("sector", "N/A"),
                    "industry": info.get("industry", "N/A"),
                    "country": info.get("country", "N/A"),
                    "city": info.get("city", "N/A"),
                    "website": info.get("website", "N/A"),
                    "business_summary": info.get("longBusinessSummary", "N/A")[:500] + "..." if info.get("longBusinessSummary") and len(info.get("longBusinessSummary", "")) > 500 else info.get("longBusinessSummary", "N/A")
                },
                "key_stats": {
                    "market_cap": info.get("marketCap", "N/A"),
                    "enterprise_value": info.get("enterpriseValue", "N/A"),
                    "employees": info.get("fullTimeEmployees", "N/A"),
                    "founded": info.get("foundedYear", "N/A") or "N/A",
                    "exchange": info.get("exchange", "N/A"),
                    "currency": info.get("currency", "N/A")
                }
            }
            
            # Get peer comparison data
            peer_comparison = self._get_peer_comparison(symbol, info.get("industry", ""))
            
            # Get financial highlights
            financial_highlights = {
                "valuation_metrics": {
                    "pe_ratio": info.get("trailingPE", "N/A"),
                    "forward_pe": info.get("forwardPE", "N/A"),
                    "peg_ratio": info.get("pegRatio", "N/A"),
                    "price_to_book": info.get("priceToBook", "N/A"),
                    "price_to_sales": info.get("priceToSalesTrailing12Months", "N/A"),
                    "enterprise_to_revenue": info.get("enterpriseToRevenue", "N/A"),
                    "enterprise_to_ebitda": info.get("enterpriseToEbitda", "N/A")
                },
                "profitability_metrics": {
                    "profit_margin": info.get("profitMargins", "N/A"),
                    "operating_margin": info.get("operatingMargins", "N/A"),
                    "return_on_assets": info.get("returnOnAssets", "N/A"),
                    "return_on_equity": info.get("returnOnEquity", "N/A"),
                    "gross_margin": info.get("grossMargins", "N/A")
                },
                "growth_metrics": {
                    "revenue_growth": info.get("revenueGrowth", "N/A"),
                    "earnings_growth": info.get("earningsGrowth", "N/A"),
                    "revenue_per_share": info.get("revenuePerShare", "N/A"),
                    "quarterly_revenue_growth": info.get("quarterlyRevenueGrowth", "N/A"),
                    "quarterly_earnings_growth": info.get("quarterlyEarningsGrowth", "N/A")
                },
                "financial_health": {
                    "total_cash": info.get("totalCash", "N/A"),
                    "total_debt": info.get("totalDebt", "N/A"),
                    "debt_to_equity": info.get("debtToEquity", "N/A"),
                    "current_ratio": info.get("currentRatio", "N/A"),
                    "quick_ratio": info.get("quickRatio", "N/A"),
                    "cash_per_share": info.get("totalCashPerShare", "N/A")
                }
            }
            
            # Get analyst information
            analyst_info = {
                "recommendation": info.get("recommendationKey", "N/A"),
                "recommendation_mean": info.get("recommendationMean", "N/A"),
                "number_of_analyst_opinions": info.get("numberOfAnalystOpinions", "N/A"),
                "target_high_price": info.get("targetHighPrice", "N/A"),
                "target_low_price": info.get("targetLowPrice", "N/A"),
                "target_mean_price": info.get("targetMeanPrice", "N/A"),
                "target_median_price": info.get("targetMedianPrice", "N/A")
            }
            
            # Compile comprehensive analysis
            comprehensive_data = {
                "symbol": symbol,
                "analysis_date": datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                "company_profile": company_profile,
                "financial_highlights": financial_highlights,
                "analyst_information": analyst_info,
                "peer_comparison": peer_comparison,
                "key_investment_points": self._generate_key_points(info, financial_highlights)
            }
            
            return json.dumps(comprehensive_data, indent=2, default=str)
            
        except Exception as e:
            return f"Error in company analysis for {symbol}: {str(e)}"
    
    def _get_peer_comparison(self, symbol: str, industry: str) -> dict:
        """Get peer comparison data based on industry with enhanced sector matching"""
        try:
            print(f"🔍 Finding peers for {symbol} in {industry} industry...")
            
            # Enhanced industry peer mappings
            industry_peers = {
                # Technology
                "Technology": ["AAPL", "MSFT", "GOOGL", "AMZN", "META"],
                "Consumer Electronics": ["AAPL", "TSLA", "NVDA", "AMD"],
                "Software": ["MSFT", "ORCL", "CRM", "ADBE", "NOW", "INTU"],
                "Semiconductors": ["NVDA", "AMD", "INTC", "QCOM", "AVGO", "TSM"],
                "Internet Content & Information": ["GOOGL", "META", "NFLX", "UBER"],
                
                # Communication Services
                "Communication Services": ["VEON", "VZ", "T", "TMUS", "S"],
                "Telecom Services": ["VEON", "VZ", "T", "TMUS", "BCE", "TEF"],
                "Telecommunications": ["VEON", "VZ", "T", "TMUS", "BCE"],
                "Wireless Telecommunication Services": ["VZ", "T", "TMUS", "VEON"],
                
                # Automotive
                "Auto Manufacturers": ["TSLA", "F", "GM", "TM", "RIVN"],
                "Electric Vehicles": ["TSLA", "RIVN", "LCID", "NIO", "XPEV"],
                
                # Financial
                "Banks": ["JPM", "BAC", "WFC", "C", "GS"],
                "Financial Services": ["JPM", "BAC", "WFC", "GS", "MS"],
                "Credit Services": ["V", "MA", "AXP", "DFS"],
                "Insurance": ["BRK.A", "PG", "UNH", "CVS"],
                
                # Healthcare
                "Healthcare": ["JNJ", "PFE", "UNH", "ABBV", "MRK"],
                "Biotechnology": ["AMGN", "GILD", "BIIB", "REGN"],
                "Medical Devices": ["JNJ", "ABT", "MDT", "DHR"],
                "Drug Manufacturers": ["PFE", "JNJ", "MRK", "ABBV", "LLY"],
                
                # Energy
                "Energy": ["XOM", "CVX", "COP", "EOG", "SLB"],
                "Oil & Gas": ["XOM", "CVX", "COP", "EOG", "BP"],
                
                # Consumer
                "Retail": ["AMZN", "WMT", "TGT", "COST", "HD"],
                "Consumer Cyclical": ["AMZN", "TSLA", "HD", "NKE"],
                "Consumer Defensive": ["WMT", "PG", "KO", "PEP"],
                
                # Industrial
                "Industrials": ["BA", "CAT", "GE", "MMM", "HON"],
                "Aerospace & Defense": ["BA", "LMT", "RTX", "NOC"],
            }
            
            # Find relevant peers with multiple matching strategies
            peers = []
            matched_industry = None
            
            # Strategy 1: Exact industry match
            for ind, peer_list in industry_peers.items():
                if industry and ind.lower() == industry.lower():
                    peers = [peer for peer in peer_list if peer != symbol][:4]
                    matched_industry = ind
                    break
            
            # Strategy 2: Partial industry match
            if not peers and industry:
                for ind, peer_list in industry_peers.items():
                    if any(word in industry.lower() for word in ind.lower().split()):
                        peers = [peer for peer in peer_list if peer != symbol][:4]
                        matched_industry = ind
                        break
            
            # Strategy 3: Keyword matching
            if not peers and industry:
                industry_keywords = {
                    "telecom": "Communication Services",
                    "communication": "Communication Services", 
                    "software": "Software",
                    "tech": "Technology",
                    "bank": "Financial Services",
                    "finance": "Financial Services",
                    "health": "Healthcare",
                    "pharma": "Healthcare",
                    "energy": "Energy",
                    "oil": "Energy",
                    "retail": "Retail",
                    "auto": "Auto Manufacturers"
                }
                
                for keyword, mapped_industry in industry_keywords.items():
                    if keyword in industry.lower():
                        peers = [peer for peer in industry_peers.get(mapped_industry, []) if peer != symbol][:4]
                        matched_industry = mapped_industry
                        break
            
            # Strategy 4: Default fallback
            if not peers:
                peers = ["AAPL", "MSFT", "GOOGL", "AMZN"]
                peers = [peer for peer in peers if peer != symbol][:3]
                matched_industry = "Technology (Default)"
            
            print(f"✅ Found {len(peers)} peers for {symbol}: {peers} (Industry: {matched_industry})")
            
            peer_data = []
            for peer in peers:
                try:
                    peer_ticker = yf.Ticker(peer)
                    peer_info = peer_ticker.info
                    
                    peer_data.append({
                        "symbol": peer,
                        "company_name": peer_info.get("shortName", peer),
                        "market_cap": peer_info.get("marketCap", "N/A"),
                        "pe_ratio": peer_info.get("trailingPE", "N/A"),
                        "revenue_growth": peer_info.get("revenueGrowth", "N/A"),
                        "profit_margin": peer_info.get("profitMargins", "N/A"),
                        "return_on_equity": peer_info.get("returnOnEquity", "N/A"),
                        "debt_to_equity": peer_info.get("debtToEquity", "N/A")
                    })
                except:
                    continue
            
            return {
                "industry": industry,
                "peers": peer_data,
                "comparison_metrics": ["market_cap", "pe_ratio", "revenue_growth", "profit_margin", "return_on_equity", "debt_to_equity"]
            }
            
        except Exception as e:
            return {"error": f"Error getting peer comparison: {str(e)}"}
    
    def _generate_key_points(self, info: dict, financial_highlights: dict) -> dict:
        """Generate key investment points based on financial data"""
        bullish_points = []
        bearish_points = []
        neutral_points = []
        
        try:
            # Analyze profitability
            profit_margin = financial_highlights.get("profitability_metrics", {}).get("profit_margin")
            if profit_margin and profit_margin != "N/A" and profit_margin > 0.15:
                bullish_points.append(f"Strong profit margin of {profit_margin:.1%}")
            elif profit_margin and profit_margin != "N/A" and profit_margin < 0.05:
                bearish_points.append(f"Low profit margin of {profit_margin:.1%}")
            
            # Analyze growth
            revenue_growth = financial_highlights.get("growth_metrics", {}).get("revenue_growth")
            if revenue_growth and revenue_growth != "N/A" and revenue_growth > 0.1:
                bullish_points.append(f"Strong revenue growth of {revenue_growth:.1%}")
            elif revenue_growth and revenue_growth != "N/A" and revenue_growth < 0:
                bearish_points.append(f"Negative revenue growth of {revenue_growth:.1%}")
            
            # Analyze valuation
            pe_ratio = financial_highlights.get("valuation_metrics", {}).get("pe_ratio")
            if pe_ratio and pe_ratio != "N/A":
                if pe_ratio < 15:
                    bullish_points.append(f"Attractive P/E ratio of {pe_ratio:.1f}")
                elif pe_ratio > 30:
                    bearish_points.append(f"High P/E ratio of {pe_ratio:.1f}")
            
            # Analyze debt
            debt_to_equity = financial_highlights.get("financial_health", {}).get("debt_to_equity")
            if debt_to_equity and debt_to_equity != "N/A":
                if debt_to_equity < 0.3:
                    bullish_points.append(f"Low debt-to-equity ratio of {debt_to_equity:.2f}")
                elif debt_to_equity > 1.0:
                    bearish_points.append(f"High debt-to-equity ratio of {debt_to_equity:.2f}")
            
            # Analyze ROE
            roe = financial_highlights.get("profitability_metrics", {}).get("return_on_equity")
            if roe and roe != "N/A":
                if roe > 0.15:
                    bullish_points.append(f"Strong return on equity of {roe:.1%}")
                elif roe < 0.05:
                    bearish_points.append(f"Low return on equity of {roe:.1%}")
            
            # Market cap analysis
            market_cap = info.get("marketCap")
            if market_cap and market_cap > 100_000_000_000:  # > $100B
                neutral_points.append("Large-cap stock with established market position")
            elif market_cap and market_cap < 2_000_000_000:  # < $2B
                neutral_points.append("Small-cap stock with higher growth potential and risk")
            
            # Ensure we have at least some points
            if not bullish_points:
                bullish_points.append("Market presence in established industry")
            if not bearish_points:
                bearish_points.append("Market volatility and competition risks")
            
            return {
                "bullish_factors": bullish_points[:5],  # Limit to top 5
                "bearish_factors": bearish_points[:5],  # Limit to top 5
                "neutral_factors": neutral_points[:3]   # Limit to top 3
            }
            
        except Exception as e:
            return {
                "bullish_factors": ["Established market presence"],
                "bearish_factors": ["Market volatility risks"],
                "neutral_factors": ["Analysis data incomplete"],
                "error": str(e)
            }