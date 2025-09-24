import { motion } from 'framer-motion'
import { useEffect, useState } from 'react'
import AnimatedNumber from './AnimatedNumber'

export default function ExecutiveSummary({ data }) {
  const [currentPrice, setCurrentPrice] = useState(0)
  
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
              <span className="font-medium">{data.market_cap || data['Market Capitalization'] || 'N/A'}</span>
            </div>
            <div className="flex justify-between border-b border-gray-800 pb-2">
              <span className="text-gray-400">P/E Ratio</span>
              <span className="font-medium">{data.pe_ratio || data['P/E Ratio'] || 'N/A'}</span>
            </div>
            <div className="flex justify-between">
              <span className="text-gray-400">Analyst Rating</span>
              <span className="font-medium text-green-400">{data.rating || data['Analyst Rating'] || 'N/A'}</span>
            </div>
          </div>
        </div>
        
        <div className="bg-gray-900/50 rounded-xl p-4 border border-gray-800">
          <h3 className="text-lg font-medium mb-3">52-Week Range</h3>
          <div className="h-8 bg-gray-800 rounded-full overflow-hidden relative">
            <div
              className="absolute inset-0 bg-gradient-to-r from-red-500/50 via-yellow-500/50 to-green-500/50"
              style={{
                left: `${((parseFloat(data.latest_price || data['Latest Price'] || '0') - parseFloat(data.week_52_low || data['52-Week Low'] || '0')) /
                      (parseFloat(data.week_52_high || data['52-Week High'] || '1') - parseFloat(data.week_52_low || data['52-Week Low'] || '0'))) * 100}%`,
                width: '2px',
                transform: 'translateX(-1px)'
              }}
            ></div>
            <div className="flex justify-between text-xs mt-2">
              <span>${data.week_52_low || data['52-Week Low'] || '0'}</span>
              <span>${data.week_52_high || data['52-Week High'] || '0'}</span>
            </div>
          </div>
          
          <div className="mt-6">
            <h3 className="text-lg font-medium mb-3">Valuation</h3>
            <div className="flex items-center space-x-4">
              <div className="flex-1">
                <div className="h-2 bg-gray-800 rounded-full overflow-hidden">
                  <div
                    className="h-full bg-cyan-500"
                    style={{ width: `${Math.min(parseFloat(data.pe_ratio || data['P/E Ratio'] || '0') / 50 * 100, 100)}%` }}
                  ></div>
                </div>
              </div>
              <span className="text-sm text-gray-400">P/E Ratio: {data.pe_ratio || data['P/E Ratio'] || 'N/A'}</span>
            </div>
          </div>
        </div>
      </div>
    </motion.section>
  )
}