"""
Quick test to verify the API is working with US stocks
"""
import requests
import json

def test_api_with_us_stock():
    print("🧪 Testing API with US stock (AAPL)...")
    
    try:
        response = requests.post(
            "http://localhost:8000/analyze-stock",
            json={"symbol": "AAPL"},
            timeout=180  # 3 minutes timeout
        )
        
        if response.status_code == 200:
            data = response.json()
            print("✅ API Response received successfully!")
            print(f"📊 Stock: {data.get('stock_symbol', 'N/A')}")
            print(f"💰 Latest Price: {data.get('latest_price', 'N/A')}")
            print(f"📈 52W High: {data.get('high_52w', 'N/A')}")
            print(f"📉 52W Low: {data.get('low_52w', 'N/A')}")
            print(f"🏢 Market Cap: {data.get('market_cap', 'N/A')}")
            print(f"📊 P/E Ratio: {data.get('pe_ratio', 'N/A')}")
            print(f"📈 Price Change %: {data.get('price_change_percent', 'N/A')}")
            print(f"🕒 Analysis Time: {data.get('analysis_timestamp', 'N/A')}")
            
            # Save response for frontend testing
            with open('api_test_response.json', 'w') as f:
                json.dump(data, f, indent=2, default=str)
            print("💾 Response saved to api_test_response.json")
            
        else:
            print(f"❌ API Error: {response.status_code}")
            print(f"Response: {response.text}")
            
    except requests.exceptions.RequestException as e:
        print(f"❌ Connection Error: {e}")
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    test_api_with_us_stock()