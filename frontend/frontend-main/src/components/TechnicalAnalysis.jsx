import { motion } from 'framer-motion'
import { FaChartLine, FaArrowUp, FaArrowDown, FaWaveSquare, FaChartBar } from 'react-icons/fa'

export default function TechnicalAnalysis({ data }) {
  if (!data?.chart_data?.data?.technical_indicators) return null

  const technicalData = data.chart_data.data.technical_indicators
  const latestData = technicalData[technicalData.length - 1]

  // Extract current technical values
  const currentRSI = latestData?.rsi || 50
  const currentMACD = latestData?.macd || 0
  const currentMACDSignal = latestData?.macd_signal || 0
  const currentPrice = data.latest_price || 0
  const sma20 = latestData?.sma_20 || 0
  const sma50 = latestData?.sma_50 || 0
  const sma200 = latestData?.sma_200 || 0

  // Technical analysis logic
  const getRSISignal = (rsi) => {
    if (rsi > 70) return { signal: 'Overbought', color: 'text-red-400', bg: 'bg-red-900/20' }
    if (rsi < 30) return { signal: 'Oversold', color: 'text-green-400', bg: 'bg-green-900/20' }
    return { signal: 'Neutral', color: 'text-yellow-400', bg: 'bg-yellow-900/20' }
  }

  const getMACDSignal = (macd, signal) => {
    if (macd > signal) return { signal: 'Bullish', color: 'text-green-400', bg: 'bg-green-900/20' }
    return { signal: 'Bearish', color: 'text-red-400', bg: 'bg-red-900/20' }
  }

  const getTrendSignal = (price, sma20, sma50, sma200) => {
    if (price > sma20 && sma20 > sma50 && sma50 > sma200) {
      return { signal: 'Strong Uptrend', color: 'text-green-400', bg: 'bg-green-900/20' }
    }
    if (price > sma50 && sma50 > sma200) {
      return { signal: 'Uptrend', color: 'text-green-300', bg: 'bg-green-900/20' }
    }
    if (price < sma20 && sma20 < sma50 && sma50 < sma200) {
      return { signal: 'Strong Downtrend', color: 'text-red-400', bg: 'bg-red-900/20' }
    }
    if (price < sma50) {
      return { signal: 'Downtrend', color: 'text-red-300', bg: 'bg-red-900/20' }
    }
    return { signal: 'Sideways', color: 'text-yellow-400', bg: 'bg-yellow-900/20' }
  }

  const rsiSignal = getRSISignal(currentRSI)
  const macdSignal = getMACDSignal(currentMACD, currentMACDSignal)
  const trendSignal = getTrendSignal(currentPrice, sma20, sma50, sma200)

  return (
    <motion.div
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.6, delay: 0.3 }}
      className="bg-gray-900/50 backdrop-blur-sm border border-gray-800 rounded-2xl p-6"
    >
      <div className="flex items-center gap-3 mb-6">
        <FaChartLine className="w-6 h-6 text-cyan-400" />
        <h2 className="text-2xl font-bold text-white">Technical Analysis</h2>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mb-6">
        {/* RSI Indicator */}
        <div className="p-4 bg-gray-800/50 rounded-xl border border-gray-700">
          <div className="flex items-center justify-between mb-2">
            <h3 className="text-gray-400 text-sm font-medium">RSI (14)</h3>
            <div className={`px-2 py-1 rounded text-xs font-medium ${rsiSignal.bg} ${rsiSignal.color}`}>
              {rsiSignal.signal}
            </div>
          </div>
          <p className="text-2xl font-bold text-white">{currentRSI?.toFixed(1) || 'N/A'}</p>
          <div className="mt-2 h-2 bg-gray-700 rounded-full overflow-hidden">
            <div 
              className={`h-full transition-all duration-500 ${
                currentRSI > 70 ? 'bg-red-400' : currentRSI < 30 ? 'bg-green-400' : 'bg-yellow-400'
              }`}
              style={{ width: `${Math.min(currentRSI, 100)}%` }}
            />
          </div>
        </div>

        {/* MACD Indicator */}
        <div className="p-4 bg-gray-800/50 rounded-xl border border-gray-700">
          <div className="flex items-center justify-between mb-2">
            <h3 className="text-gray-400 text-sm font-medium">MACD</h3>
            <div className={`px-2 py-1 rounded text-xs font-medium ${macdSignal.bg} ${macdSignal.color}`}>
              {macdSignal.signal}
            </div>
          </div>
          <p className="text-2xl font-bold text-white">{currentMACD?.toFixed(3) || 'N/A'}</p>
          <p className="text-sm text-gray-400">Signal: {currentMACDSignal?.toFixed(3) || 'N/A'}</p>
        </div>

        {/* Trend Analysis */}
        <div className="p-4 bg-gray-800/50 rounded-xl border border-gray-700">
          <div className="flex items-center justify-between mb-2">
            <h3 className="text-gray-400 text-sm font-medium">Trend</h3>
            <div className={`px-2 py-1 rounded text-xs font-medium ${trendSignal.bg} ${trendSignal.color}`}>
              {trendSignal.signal}
            </div>
          </div>
          <div className="space-y-1">
            <div className="flex justify-between text-sm">
              <span className="text-gray-400">SMA 20:</span>
              <span className={`${currentPrice > sma20 ? 'text-green-400' : 'text-red-400'}`}>
                ${sma20?.toFixed(2) || 'N/A'}
              </span>
            </div>
            <div className="flex justify-between text-sm">
              <span className="text-gray-400">SMA 50:</span>
              <span className={`${currentPrice > sma50 ? 'text-green-400' : 'text-red-400'}`}>
                ${sma50?.toFixed(2) || 'N/A'}
              </span>
            </div>
          </div>
        </div>

        {/* Volume Analysis */}
        <div className="p-4 bg-gray-800/50 rounded-xl border border-gray-700">
          <div className="flex items-center justify-between mb-2">
            <h3 className="text-gray-400 text-sm font-medium">Volume</h3>
            <FaChartBar className="w-4 h-4 text-cyan-400" />
          </div>
          <p className="text-2xl font-bold text-white">
            {data.chart_data?.summary?.volume_avg ? 
              (data.chart_data.summary.volume_avg / 1000000).toFixed(1) + 'M' : 
              'N/A'
            }
          </p>
          <p className="text-sm text-gray-400">Avg Volume</p>
        </div>
      </div>

      {/* Key Levels */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
        <div className="p-4 bg-gray-800/50 rounded-xl border border-gray-700">
          <h3 className="text-lg font-semibold text-white mb-4">Key Levels</h3>
          <div className="space-y-3">
            <div className="flex justify-between items-center">
              <span className="text-gray-400">52W High:</span>
              <span className="text-green-400 font-medium">
                ${data.chart_data?.summary?.high_52w?.toFixed(2) || 'N/A'}
              </span>
            </div>
            <div className="flex justify-between items-center">
              <span className="text-gray-400">52W Low:</span>
              <span className="text-red-400 font-medium">
                ${data.chart_data?.summary?.low_52w?.toFixed(2) || 'N/A'}
              </span>
            </div>
            <div className="flex justify-between items-center">
              <span className="text-gray-400">SMA 200:</span>
              <span className={`font-medium ${currentPrice > sma200 ? 'text-green-400' : 'text-red-400'}`}>
                ${sma200?.toFixed(2) || 'N/A'}
              </span>
            </div>
          </div>
        </div>

        <div className="p-4 bg-gray-800/50 rounded-xl border border-gray-700">
          <h3 className="text-lg font-semibold text-white mb-4">Trading Signals</h3>
          <div className="space-y-3">
            <div className="flex items-center gap-2">
              {currentRSI > 70 ? (
                <FaArrowDown className="w-4 h-4 text-red-400" />
              ) : currentRSI < 30 ? (
                <FaArrowUp className="w-4 h-4 text-green-400" />
              ) : (
                <FaWaveSquare className="w-4 h-4 text-yellow-400" />
              )}
              <span className="text-sm text-gray-300">
                {currentRSI > 70 ? 'Consider selling pressure' : 
                 currentRSI < 30 ? 'Potential buying opportunity' : 
                 'Monitor for direction'}
              </span>
            </div>
            <div className="flex items-center gap-2">
              {currentMACD > currentMACDSignal ? (
                <FaArrowUp className="w-4 h-4 text-green-400" />
              ) : (
                <FaArrowDown className="w-4 h-4 text-red-400" />
              )}
              <span className="text-sm text-gray-300">
                {currentMACD > currentMACDSignal ? 'Bullish momentum' : 'Bearish momentum'}
              </span>
            </div>
            <div className="flex items-center gap-2">
              {trendSignal.signal.includes('Up') ? (
                <FaArrowUp className="w-4 h-4 text-green-400" />
              ) : trendSignal.signal.includes('Down') ? (
                <FaArrowDown className="w-4 h-4 text-red-400" />
              ) : (
                <FaWaveSquare className="w-4 h-4 text-yellow-400" />
              )}
              <span className="text-sm text-gray-300">{trendSignal.signal} confirmed</span>
            </div>
          </div>
        </div>
      </div>

      {data.enhanced_analysis && (
        <div className="mt-4 flex items-center gap-2 text-sm text-cyan-400">
          <div className="w-2 h-2 bg-cyan-400 rounded-full"></div>
          <span>Technical analysis powered by specialized AI agent with RSI, MACD, and moving averages</span>
        </div>
      )}
    </motion.div>
  )
}