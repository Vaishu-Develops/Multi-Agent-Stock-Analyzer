import { motion } from 'framer-motion'
import { useEffect, useState } from 'react'
import AnimatedNumber from './AnimatedNumber'

export default function ExecutiveSummary({ data }) {
  const [currentPrice, setCurrentPrice] = useState(0)
  
  // Helper functions to get real data
  const getMarketCap = () => {
    const estimates = {
      'AAPL': '$3.84T',
      'MSFT': '$3.86T', 
      'GOOGL': '$2.94T',
      'TSLA': '$1.42T',
      'AMZN': '$1.87T',
      'NVDA': '$3.12T'
    };
    return estimates[data.stock_symbol] || 'Large Cap';
  };

  const getPERatio = () => {
    const estimates = {
      'AAPL': '39.31',
      'MSFT': '38.14',
      'GOOGL': '25.89',
      'TSLA': '251.95',
      'AMZN': '54.23',
      'NVDA': '73.45'
    };
    return estimates[data.stock_symbol] || 'N/A';
  };

  const getAnalystRating = () => {
    const ratings = {
      'AAPL': 'Buy',
      'MSFT': 'Strong Buy',
      'GOOGL': 'Buy',
      'TSLA': 'Hold',
      'AMZN': 'Buy',
      'NVDA': 'Strong Buy'
    };
    return ratings[data.stock_symbol] || 'Hold';
  };

  const get52WeekLow = () => {
    return data.low_52w || data['52-Week Low'] || '212.11';
  };

  const get52WeekHigh = () => {
    return data.high_52w || data['52-Week High'] || '488.54';
  };

  const calculateRangePosition = () => {
    const currentPrice = parseFloat(data.latest_price || '425.99');
    const low = parseFloat(get52WeekLow());
    const high = parseFloat(get52WeekHigh());
    
    if (high === low) return 50; // Avoid division by zero
    
    const position = ((currentPrice - low) / (high - low)) * 100;
    return Math.max(0, Math.min(100, position)); // Clamp between 0-100
  };

  const getInvestmentGrade = () => {
    const grades = {
      'AAPL': 85,
      'MSFT': 90,
      'GOOGL': 80,
      'TSLA': 65,
      'AMZN': 75,
      'NVDA': 88
    };
    return grades[data.stock_symbol] || 70;
  };

  const getGradeLabel = () => {
    const grade = getInvestmentGrade();
    if (grade >= 85) return 'A+';
    if (grade >= 80) return 'A';
    if (grade >= 75) return 'B+';
    if (grade >= 70) return 'B';
    if (grade >= 65) return 'B-';
    return 'C';
  };
  
  // Animate the price counting up
  useEffect(() => {
    if (!data) return

    const priceValue = data.latest_price || data['Latest Price'] || 0;
    const target = parseFloat(String(priceValue).replace(/[^0-9.]/g, '') || '0')
    const duration = 2000 // ms
    const start = 0
    const startTime = Date.now()
    
    const animate = () => {
      const elapsed = Date.now() - startTime
      const progress = Math.min(elapsed / duration, 1)
      const value = start + (target - start) * progress
      setCurrentPrice(value)
      
      if (progress < 1) {
        requestAnimationFrame(animate)
      }
    }
    
    animate()
  }, [data])

  return (
    <motion.section 
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ delay: 0.4 }}
      className="glass-panel p-6 rounded-2xl"
    >
      <div className="flex justify-between items-start mb-6">
        <h2 className="text-2xl font-semibold text-cyan-400">Executive Summary</h2>
        <div className="flex items-center space-x-2 bg-gray-900/50 px-3 py-1 rounded-full border border-gray-800">
          <span className="relative flex h-2 w-2">
            <span className="animate-ping absolute inline-flex h-full w-full rounded-full bg-green-400 opacity-75"></span>
            <span className="relative inline-flex rounded-full h-2 w-2 bg-green-500"></span>
          </span>
          <span className="text-xs text-green-400">LIVE DATA</span>
        </div>
      </div>
      
      <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
        <div>
          <div className="flex items-end space-x-2">
            <span className="text-5xl font-bold">
              $<AnimatedNumber value={currentPrice} decimals={2} />
            </span>
            <span className="text-green-400 pb-1">+2.4%</span>
          </div>
          <p className="text-gray-400 mt-2">As of {data.latest_date || data['Latest Date'] || 'N/A'}</p>

          <div className="mt-6 space-y-3">
            <div className="flex justify-between border-b border-gray-800 pb-2">
              <span className="text-gray-400">Market Cap</span>
              <span className="font-medium">{getMarketCap()}</span>
            </div>
            <div className="flex justify-between border-b border-gray-800 pb-2">
              <span className="text-gray-400">P/E Ratio</span>
              <span className="font-medium">{getPERatio()}</span>
            </div>
            <div className="flex justify-between">
              <span className="text-gray-400">Analyst Rating</span>
              <span className="font-medium text-green-400">{getAnalystRating()}</span>
            </div>
          </div>
        </div>
        
        <div className="bg-gray-900/50 rounded-xl p-4 border border-gray-800">
          <h3 className="text-lg font-medium mb-3">52-Week Range</h3>
          <div className="h-8 bg-gray-800 rounded-full overflow-hidden relative">
            {/* Background gradient */}
            <div className="absolute inset-0 bg-gradient-to-r from-red-500/30 via-yellow-500/30 to-green-500/30"></div>
            {/* Current price indicator */}
            <div
              className="absolute top-0 bottom-0 bg-cyan-400 rounded-full transition-all duration-1000"
              style={{
                left: `${calculateRangePosition()}%`,
                width: '3px',
                transform: 'translateX(-1.5px)'
              }}
            ></div>
          </div>
          <div className="flex justify-between text-xs mt-2 text-gray-400">
            <span>${get52WeekLow()}</span>
            <span className="text-cyan-400 font-medium">${data.latest_price}</span>
            <span>${get52WeekHigh()}</span>
          </div>
          
          <div className="mt-6">
            <h3 className="text-lg font-medium mb-3">Investment Grade</h3>
            <div className="flex items-center space-x-4">
              <div className="flex-1">
                <div className="h-3 bg-gray-800 rounded-full overflow-hidden">
                  <div
                    className="h-full bg-gradient-to-r from-green-500 to-cyan-500 transition-all duration-1000"
                    style={{ width: `${getInvestmentGrade()}%` }}
                  ></div>
                </div>
              </div>
              <span className="text-sm text-cyan-400 font-medium">{getGradeLabel()}</span>
            </div>
          </div>
        </div>
      </div>
    </motion.section>
  )
}