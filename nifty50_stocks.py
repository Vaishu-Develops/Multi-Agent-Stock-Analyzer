# Nifty 50 Stock Symbols Database
# Complete list of NIFTY 50 stocks with their NSE symbols and company names

NIFTY_50_STOCKS = {
    # IT Services
    'TCS': {'symbol': 'TCS.NS', 'name': 'Tata Consultancy Services Limited', 'sector': 'IT Services'},
    'INFY': {'symbol': 'INFY.NS', 'name': 'Infosys Limited', 'sector': 'IT Services'},
    'WIPRO': {'symbol': 'WIPRO.NS', 'name': 'Wipro Limited', 'sector': 'IT Services'},
    'HCLTECH': {'symbol': 'HCLTECH.NS', 'name': 'HCL Technologies Limited', 'sector': 'IT Services'},
    'TECHM': {'symbol': 'TECHM.NS', 'name': 'Tech Mahindra Limited', 'sector': 'IT Services'},
    'LTIM': {'symbol': 'LTIM.NS', 'name': 'LTIMindtree Limited', 'sector': 'IT Services'},  # Updated: LTI merged to LTIM
    
    # Banking & Financial Services
    'HDFCBANK': {'symbol': 'HDFCBANK.NS', 'name': 'HDFC Bank Limited', 'sector': 'Banking'},
    'ICICIBANK': {'symbol': 'ICICIBANK.NS', 'name': 'ICICI Bank Limited', 'sector': 'Banking'},
    'SBIN': {'symbol': 'SBIN.NS', 'name': 'State Bank of India', 'sector': 'Banking'},
    'AXISBANK': {'symbol': 'AXISBANK.NS', 'name': 'Axis Bank Limited', 'sector': 'Banking'},
    'KOTAKBANK': {'symbol': 'KOTAKBANK.NS', 'name': 'Kotak Mahindra Bank Limited', 'sector': 'Banking'},
    'INDUSINDBK': {'symbol': 'INDUSINDBK.NS', 'name': 'IndusInd Bank Limited', 'sector': 'Banking'},
    'BAJFINANCE': {'symbol': 'BAJFINANCE.NS', 'name': 'Bajaj Finance Limited', 'sector': 'NBFC'},
    'BAJAJFINSV': {'symbol': 'BAJAJFINSV.NS', 'name': 'Bajaj Finserv Limited', 'sector': 'Financial Services'},
    'HDFCLIFE': {'symbol': 'HDFCLIFE.NS', 'name': 'HDFC Life Insurance Company Limited', 'sector': 'Insurance'},
    'SBILIFE': {'symbol': 'SBILIFE.NS', 'name': 'SBI Life Insurance Company Limited', 'sector': 'Insurance'},
    
    # Oil & Gas
    'RELIANCE': {'symbol': 'RELIANCE.NS', 'name': 'Reliance Industries Limited', 'sector': 'Oil & Gas'},
    'ONGC': {'symbol': 'ONGC.NS', 'name': 'Oil and Natural Gas Corporation Limited', 'sector': 'Oil & Gas'},
    'BPCL': {'symbol': 'BPCL.NS', 'name': 'Bharat Petroleum Corporation Limited', 'sector': 'Oil & Gas'},
    'IOC': {'symbol': 'IOC.NS', 'name': 'Indian Oil Corporation Limited', 'sector': 'Oil & Gas'},
    
    # FMCG
    'HINDUNILVR': {'symbol': 'HINDUNILVR.NS', 'name': 'Hindustan Unilever Limited', 'sector': 'FMCG'},
    'ITC': {'symbol': 'ITC.NS', 'name': 'ITC Limited', 'sector': 'FMCG'},
    'NESTLEIND': {'symbol': 'NESTLEIND.NS', 'name': 'Nestle India Limited', 'sector': 'FMCG'},
    'BRITANNIA': {'symbol': 'BRITANNIA.NS', 'name': 'Britannia Industries Limited', 'sector': 'FMCG'},
    
    # Automotive
    'TATAMOTORS': {'symbol': 'TATAMOTORS.NS', 'name': 'Tata Motors Limited', 'sector': 'Automotive'},
    'M&M': {'symbol': 'M&M.NS', 'name': 'Mahindra & Mahindra Limited', 'sector': 'Automotive'},
    'MARUTI': {'symbol': 'MARUTI.NS', 'name': 'Maruti Suzuki India Limited', 'sector': 'Automotive'},
    'BAJAJ-AUTO': {'symbol': 'BAJAJ-AUTO.NS', 'name': 'Bajaj Auto Limited', 'sector': 'Automotive'},
    'EICHERMOT': {'symbol': 'EICHERMOT.NS', 'name': 'Eicher Motors Limited', 'sector': 'Automotive'},
    
    # Pharma
    'SUNPHARMA': {'symbol': 'SUNPHARMA.NS', 'name': 'Sun Pharmaceutical Industries Limited', 'sector': 'Pharma'},
    'DRREDDY': {'symbol': 'DRREDDY.NS', 'name': 'Dr. Reddys Laboratories Limited', 'sector': 'Pharma'},
    'CIPLA': {'symbol': 'CIPLA.NS', 'name': 'Cipla Limited', 'sector': 'Pharma'},
    'DIVISLAB': {'symbol': 'DIVISLAB.NS', 'name': 'Divi\'s Laboratories Limited', 'sector': 'Pharma'},
    
    # Infrastructure & Construction
    'LT': {'symbol': 'LT.NS', 'name': 'Larsen & Toubro Limited', 'sector': 'Infrastructure'},
    'ULTRACEMCO': {'symbol': 'ULTRACEMCO.NS', 'name': 'UltraTech Cement Limited', 'sector': 'Cement'},
    'GRASIM': {'symbol': 'GRASIM.NS', 'name': 'Grasim Industries Limited', 'sector': 'Cement'},
    'POWERGRID': {'symbol': 'POWERGRID.NS', 'name': 'Power Grid Corporation of India Limited', 'sector': 'Power'},
    'NTPC': {'symbol': 'NTPC.NS', 'name': 'NTPC Limited', 'sector': 'Power'},
    
    # Metals & Mining
    'TATASTEEL': {'symbol': 'TATASTEEL.NS', 'name': 'Tata Steel Limited', 'sector': 'Metals'},
    'HINDALCO': {'symbol': 'HINDALCO.NS', 'name': 'Hindalco Industries Limited', 'sector': 'Metals'},
    'JSWSTEEL': {'symbol': 'JSWSTEEL.NS', 'name': 'JSW Steel Limited', 'sector': 'Metals'},
    'COALINDIA': {'symbol': 'COALINDIA.NS', 'name': 'Coal India Limited', 'sector': 'Mining'},
    
    # Telecom
    'BHARTIARTL': {'symbol': 'BHARTIARTL.NS', 'name': 'Bharti Airtel Limited', 'sector': 'Telecom'},
    
    # Consumer Goods
    'ASIANPAINT': {'symbol': 'ASIANPAINT.NS', 'name': 'Asian Paints Limited', 'sector': 'Paints'},
    'TITAN': {'symbol': 'TITAN.NS', 'name': 'Titan Company Limited', 'sector': 'Jewellery'},
    
    # Others
    'ADANIPORTS': {'symbol': 'ADANIPORTS.NS', 'name': 'Adani Ports and Special Economic Zone Limited', 'sector': 'Ports'},
    'HEROMOTOCO': {'symbol': 'HEROMOTOCO.NS', 'name': 'Hero MotoCorp Limited', 'sector': 'Automotive'},
    'UPL': {'symbol': 'UPL.NS', 'name': 'UPL Limited', 'sector': 'Chemicals'},
    'SHREECEM': {'symbol': 'SHREECEM.NS', 'name': 'Shree Cement Limited', 'sector': 'Cement'},
    'TATACONSUM': {'symbol': 'TATACONSUM.NS', 'name': 'Tata Consumer Products Limited', 'sector': 'FMCG'},
}

# Alternative symbol mappings for common variations
SYMBOL_VARIATIONS = {
    'MM': 'M&M',
    'BAJAJ AUTO': 'BAJAJ-AUTO',
    'BAJAJAUTO': 'BAJAJ-AUTO',
    'LTI': 'LTIM',  # LTI merged with Mindtree to become LTIM
    'LTTS': 'LTTS.NS',  # L&T Technology Services
    'MAHINDRA': 'M&M',
    'LTIINFOTECH': 'LTIM',
}

def get_nifty_50_symbol_info(symbol):
    """Get comprehensive info for Nifty 50 symbols"""
    # Clean up the symbol
    symbol = symbol.upper().strip()
    
    # Check direct match
    if symbol in NIFTY_50_STOCKS:
        return NIFTY_50_STOCKS[symbol]
    
    # Check variations
    if symbol in SYMBOL_VARIATIONS:
        mapped_symbol = SYMBOL_VARIATIONS[symbol]
        if mapped_symbol in NIFTY_50_STOCKS:
            return NIFTY_50_STOCKS[mapped_symbol]
    
    # If symbol ends with .NS, try without it
    if symbol.endswith('.NS'):
        base_symbol = symbol[:-3]
        if base_symbol in NIFTY_50_STOCKS:
            return NIFTY_50_STOCKS[base_symbol]
    
    return None

def get_all_nifty_50_symbols():
    """Return all Nifty 50 symbols for validation"""
    return list(NIFTY_50_STOCKS.keys())

def is_nifty_50_stock(symbol):
    """Check if a symbol is in Nifty 50"""
    return get_nifty_50_symbol_info(symbol) is not None