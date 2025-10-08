"""
Direct test of the main analysis function to check backend data structure
"""
import sys
import os

# Add backend to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

try:
    # Test just the financial tool directly without CrewAI
    from backend.tools.financial_tools import YFinanceStockTool
    import json
    
    def test_financial_tool():
        print("🧪 Testing Financial Tool directly...")
        
        stock_tool = YFinanceStockTool()
        
        # Test with US stock
        try:
            print("\n📊 Testing with AAPL...")
            result = stock_tool._run("AAPL")
            data = json.loads(result)
            
            print("✅ Financial tool working!")
            print("📋 Data structure:")
            for key, value in data.items():
                print(f"  {key}: {value}")
            
            return data
            
        except Exception as e:
            print(f"❌ Error with AAPL: {e}")
            return None

    if __name__ == "__main__":
        test_financial_tool()
        
except ImportError as e:
    print(f"❌ Import Error: {e}")
    print("Missing dependencies for full system")