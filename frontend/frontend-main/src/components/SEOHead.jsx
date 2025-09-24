import { useEffect } from 'react';

const SEOHead = ({ 
  title = "AI Financial Analyst - Real-Time Stock Analysis & Investment Insights",
  description = "Get comprehensive AI-powered stock analysis, real-time market data, investment recommendations, and financial insights. Analyze any stock with advanced AI algorithms.",
  keywords = "AI stock analysis, financial analyst, investment insights, stock market analysis, real-time stock data",
  stockSymbol = null,
  stockData = null
}) => {
  useEffect(() => {
    // Update document title
    document.title = title;
    
    // Update meta description
    const metaDescription = document.querySelector('meta[name="description"]');
    if (metaDescription) {
      metaDescription.setAttribute('content', description);
    }
    
    // Update meta keywords
    const metaKeywords = document.querySelector('meta[name="keywords"]');
    if (metaKeywords) {
      metaKeywords.setAttribute('content', keywords);
    }
    
    // Update Open Graph tags
    const ogTitle = document.querySelector('meta[property="og:title"]');
    if (ogTitle) {
      ogTitle.setAttribute('content', title);
    }
    
    const ogDescription = document.querySelector('meta[property="og:description"]');
    if (ogDescription) {
      ogDescription.setAttribute('content', description);
    }
    
    // Update Twitter tags
    const twitterTitle = document.querySelector('meta[property="twitter:title"]');
    if (twitterTitle) {
      twitterTitle.setAttribute('content', title);
    }
    
    const twitterDescription = document.querySelector('meta[property="twitter:description"]');
    if (twitterDescription) {
      twitterDescription.setAttribute('content', description);
    }
    
    // Add structured data for specific stock analysis
    if (stockSymbol && stockData) {
      const existingScript = document.querySelector('#stock-structured-data');
      if (existingScript) {
        existingScript.remove();
      }
      
      const structuredData = {
        "@context": "https://schema.org",
        "@type": ["FinancialProduct", "Dataset", "SoftwareApplication"],
        "name": `${stockData.company} (${stockSymbol}) Stock Analysis`,
        "description": `AI-powered financial analysis of ${stockData.company} stock including price data, market metrics, and investment recommendations`,
        "url": `https://financial-analyst-ai.com/analyze/${stockSymbol}`,
        "dateModified": new Date().toISOString(),
        "datePublished": new Date().toISOString(),
        "provider": {
          "@type": "Organization",
          "name": "Financial Analyst AI",
          "url": "https://financial-analyst-ai.com"
        },
        "creator": {
          "@type": "Organization",
          "name": "Financial Analyst AI"
        },
        "offers": {
          "@type": "Offer",
          "price": stockData.latest_price,
          "priceCurrency": "USD",
          "availability": "https://schema.org/InStock",
          "validFrom": new Date().toISOString()
        },
        "mainEntity": {
          "@type": "Corporation",
          "name": stockData.company,
          "tickerSymbol": stockSymbol,
          "exchange": "NASDAQ"
        },
        "about": {
          "@type": "Thing",
          "name": `${stockData.company} Stock Analysis`,
          "description": `Comprehensive AI analysis of ${stockData.company} including financial metrics, risk assessment, and investment outlook`
        },
        "keywords": `${stockSymbol}, ${stockData.company}, stock analysis, AI financial analysis, investment research`,
        "additionalProperty": [
          {
            "@type": "PropertyValue",
            "name": "Current Stock Price",
            "value": stockData.latest_price,
            "unitCode": "USD"
          },
          {
            "@type": "PropertyValue",
            "name": "Market Capitalization",
            "value": stockData.market_cap,
            "unitCode": "USD"
          },
          {
            "@type": "PropertyValue",
            "name": "Price-to-Earnings Ratio",
            "value": stockData.pe_ratio
          },
          {
            "@type": "PropertyValue",
            "name": "52 Week High",
            "value": stockData.week_52_high,
            "unitCode": "USD"
          },
          {
            "@type": "PropertyValue",
            "name": "52 Week Low",
            "value": stockData.week_52_low,
            "unitCode": "USD"
          },
          {
            "@type": "PropertyValue",
            "name": "Analysis Date",
            "value": stockData.latest_date
          },
          {
            "@type": "PropertyValue",
            "name": "AI Recommendation",
            "value": stockData.rating
          }
        ]
      };
      
      const script = document.createElement('script');
      script.id = 'stock-structured-data';
      script.type = 'application/ld+json';
      script.textContent = JSON.stringify(structuredData);
      document.head.appendChild(script);
    }
  }, [title, description, keywords, stockSymbol, stockData]);

  return null; // This component doesn't render anything
};

export default SEOHead;
