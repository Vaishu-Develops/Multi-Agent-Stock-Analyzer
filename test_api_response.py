#!/usr/bin/env python3
"""
Test script to check API response format
"""

import requests
import json

def test_api_response():
    try:
        # Test the API endpoint
        response = requests.post(
            'http://localhost:8000/analyze',
            json={'symbol': 'AAPL'},
            timeout=10
        )
        
        if response.status_code == 200:
            data = response.json()
            print("✅ API Response received successfully!")
            print("\n📊 Response structure:")
            print(json.dumps(data, indent=2))
            
            print("\n🔍 Key fields check:")
            print(f"latest_price: {data.get('latest_price', 'MISSING')}")
            print(f"company: {data.get('company', 'MISSING')}")
            print(f"symbol: {data.get('symbol', 'MISSING')}")
            print(f"market_cap: {data.get('market_cap', 'MISSING')}")
            print(f"pe_ratio: {data.get('pe_ratio', 'MISSING')}")
            
        else:
            print(f"❌ API Error: {response.status_code}")
            print(f"Response: {response.text}")
            
    except requests.exceptions.ConnectionError:
        print("❌ Cannot connect to API server on localhost:8000")
        print("Make sure the API server is running!")
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    test_api_response()
