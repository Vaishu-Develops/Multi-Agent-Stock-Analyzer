"""
Test script to verify API response structure matches frontend expectations
"""
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

from backend.main import analyze_stock_enhanced
import json

def test_api_response():
    print("🧪 Testing API response structure for frontend compatibility...")
    
    # Test with a common stock
    test_symbol = "AAPL"
    
    try:
        response = analyze_stock_enhanced(test_symbol)
        
        print(f"\n📊 API Response for {test_symbol}:")
        print("=" * 50)
        
        # Check key fields that frontend expects
        expected_fields = [
            'latest_price', 'current_price',
            'high_52w', '52_week_high', 
            'low_52w', '52_week_low',
            'market_cap', 'marketCap',
            'pe_ratio', 'peRatio',
            'price_change_percent', 'change_percent',
            'analysis_timestamp', 'analysis_date',
            'analysis_type', 'analysisType'
        ]
        
        print("🔍 Checking required fields:")
        for field in expected_fields:
            value = response.get(field, "MISSING")
            status = "✅" if field in response else "❌"
            print(f"{status} {field}: {value}")
        
        print(f"\n📋 Full Response Structure:")
        for key, value in response.items():
            if key not in ['comprehensive_report', 'chart_data']:  # Skip large content
                print(f"  {key}: {value}")
        
        print(f"\n🎯 Success: {response.get('success', False)}")
        
        # Save response for debugging
        with open('test_api_response.json', 'w') as f:
            # Create a clean version without large data
            clean_response = {k: v for k, v in response.items() if k not in ['comprehensive_report']}
            json.dump(clean_response, f, indent=2, default=str)
        
        print("💾 Response saved to test_api_response.json")
        
    except Exception as e:
        print(f"❌ Error testing API: {e}")

if __name__ == "__main__":
    test_api_response()