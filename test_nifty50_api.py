#!/usr/bin/env python3
"""
Comprehensive test script for Nifty 50 stocks API
Tests all stocks and identifies which ones are causing 500 errors
"""

import requests
import json
import time
from nifty50_stocks import get_all_nifty_50_symbols, get_nifty_50_symbol_info

def test_stock_api(symbol, base_url="http://localhost:8000"):
    """Test a single stock symbol via API"""
    try:
        response = requests.post(
            f"{base_url}/analyze",
            json={"symbol": symbol},
            timeout=30
        )
        
        if response.status_code == 200:
            data = response.json()
            return {
                "symbol": symbol,
                "status": "success",
                "company": data.get("company", "Unknown"),
                "price": data.get("latest_price", 0),
                "error": None
            }
        else:
            return {
                "symbol": symbol,
                "status": "error",
                "company": None,
                "price": None,
                "error": f"HTTP {response.status_code}: {response.text[:200]}"
            }
    except requests.RequestException as e:
        return {
            "symbol": symbol,
            "status": "connection_error",
            "company": None,
            "price": None,
            "error": str(e)
        }
    except Exception as e:
        return {
            "symbol": symbol,
            "status": "unknown_error",
            "company": None,
            "price": None,
            "error": str(e)
        }

def test_all_nifty50_stocks():
    """Test all Nifty 50 stocks and generate report"""
    print("🧪 Testing All Nifty 50 Stocks API Endpoints...")
    print("=" * 60)
    
    symbols = get_all_nifty_50_symbols()
    results = {
        "success": [],
        "errors": [],
        "connection_errors": []
    }
    
    total_symbols = len(symbols)
    print(f"Testing {total_symbols} Nifty 50 stocks...\n")
    
    for i, symbol in enumerate(symbols, 1):
        print(f"[{i:2d}/{total_symbols}] Testing {symbol:12s}", end=" ... ")
        
        result = test_stock_api(symbol)
        
        if result["status"] == "success":
            print(f"✅ {result['company'][:30]:<30} ${result['price']:>8.2f}")
            results["success"].append(result)
        elif result["status"] == "connection_error":
            print(f"🔌 Connection Error")
            results["connection_errors"].append(result)
        else:
            print(f"❌ {result['error'][:50]}")
            results["errors"].append(result)
        
        # Small delay to avoid overwhelming the server
        time.sleep(0.5)
    
    # Generate summary report
    print("\n" + "=" * 60)
    print("📊 TEST SUMMARY REPORT")
    print("=" * 60)
    
    success_count = len(results["success"])
    error_count = len(results["errors"])
    connection_error_count = len(results["connection_errors"])
    
    print(f"✅ Successful: {success_count:2d}/{total_symbols} ({success_count/total_symbols*100:.1f}%)")
    print(f"❌ API Errors: {error_count:2d}/{total_symbols} ({error_count/total_symbols*100:.1f}%)")
    print(f"🔌 Connection: {connection_error_count:2d}/{total_symbols} ({connection_error_count/total_symbols*100:.1f}%)")
    
    if results["errors"]:
        print(f"\n🔍 STOCKS WITH API ERRORS ({len(results['errors'])} stocks):")
        print("-" * 40)
        for result in results["errors"]:
            nifty_info = get_nifty_50_symbol_info(result["symbol"])
            company_name = nifty_info["name"] if nifty_info else "Unknown"
            print(f"  • {result['symbol']:12s} - {company_name[:30]:30s}")
            print(f"    Error: {result['error'][:70]}")
    
    if results["connection_errors"]:
        print(f"\n🔌 CONNECTION ERRORS ({len(results['connection_errors'])} stocks):")
        print("-" * 40)
        for result in results["connection_errors"]:
            print(f"  • {result['symbol']:12s} - {result['error'][:50]}")
    
    # Save detailed results to file
    with open("nifty50_test_results.json", "w") as f:
        json.dump(results, f, indent=2)
    print(f"\n💾 Detailed results saved to: nifty50_test_results.json")
    
    return results

if __name__ == "__main__":
    # Check if API server is running
    try:
        response = requests.get("http://localhost:8000/health", timeout=5)
        if response.status_code == 200:
            print("✅ API Server is running")
            test_all_nifty50_stocks()
        else:
            print("❌ API Server not responding properly")
    except requests.RequestException:
        print("❌ API Server is not running. Please start it with:")
        print("   python api_server.py")
        print("   or")
        print("   uvicorn api_server:app --reload --port 8000")