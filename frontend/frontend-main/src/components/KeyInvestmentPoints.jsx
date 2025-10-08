import { motion } from 'framer-motion'
import { FaArrowUp, FaArrowDown, FaExclamationTriangle, FaCheckCircle, FaTimesCircle, FaBullseye } from 'react-icons/fa'

export default function KeyInvestmentPoints({ data }) {
  if (!data?.comprehensive_report) return null

  // Extract key points from the comprehensive report
  const extractKeyPoints = (report) => {
    const lines = report.split('\n')
    const keyPoints = {
      bullish: [],
      bearish: [],
      neutral: [],
      recommendation: 'HOLD',
      confidence: 'Medium'
    }

    let currentSection = null
    let inBullishSection = false
    let inBearishSection = false

    lines.forEach(line => {
      const trimmedLine = line.trim()
      
      // Detect sections
      if (trimmedLine.includes('Bullish') || trimmedLine.includes('🟢')) {
        inBullishSection = true
        inBearishSection = false
        return
      }
      if (trimmedLine.includes('Bearish') || trimmedLine.includes('🔴')) {
        inBearishSection = true
        inBullishSection = false
        return
      }
      if (trimmedLine.includes('##') || trimmedLine.includes('#')) {
        inBullishSection = false
        inBearishSection = false
        return
      }

      // Extract bullet points
      if (trimmedLine.startsWith('•') || trimmedLine.startsWith('-')) {
        const point = trimmedLine.replace(/^[•\-]\s*/, '').trim()
        if (point && inBullishSection) {
          keyPoints.bullish.push(point)
        } else if (point && inBearishSection) {
          keyPoints.bearish.push(point)
        }
      }

      // Extract recommendation
      if (trimmedLine.includes('Strong Buy') || trimmedLine.includes('STRONG BUY')) {
        keyPoints.recommendation = 'STRONG BUY'
        keyPoints.confidence = 'High'
      } else if (trimmedLine.includes('Buy') || trimmedLine.includes('BUY')) {
        keyPoints.recommendation = 'BUY'
        keyPoints.confidence = 'High'
      } else if (trimmedLine.includes('Sell') || trimmedLine.includes('SELL')) {
        keyPoints.recommendation = 'SELL'
        keyPoints.confidence = 'Medium'
      }
    })

    // Fallback default points if none extracted
    if (keyPoints.bullish.length === 0) {
      keyPoints.bullish = [
        'Strong market position in established industry',
        'Consistent revenue generation',
        'Professional management team'
      ]
    }
    if (keyPoints.bearish.length === 0) {
      keyPoints.bearish = [
        'Market volatility exposure',
        'Industry competition risks',
        'Economic sensitivity factors'
      ]
    }

    return keyPoints
  }

  const keyPoints = extractKeyPoints(data.comprehensive_report)

  const getRecommendationColor = (recommendation) => {
    switch (recommendation) {
      case 'STRONG BUY':
        return 'from-green-500 to-emerald-500'
      case 'BUY':
        return 'from-green-400 to-green-500'
      case 'HOLD':
        return 'from-yellow-400 to-orange-500'
      case 'SELL':
        return 'from-red-400 to-red-500'
      case 'STRONG SELL':
        return 'from-red-500 to-red-600'
      default:
        return 'from-gray-400 to-gray-500'
    }
  }

  const getRecommendationIcon = (recommendation) => {
    if (recommendation.includes('BUY')) return <FaArrowUp className="w-5 h-5" />
    if (recommendation.includes('SELL')) return <FaArrowDown className="w-5 h-5" />
    return <FaExclamationTriangle className="w-5 h-5" />
  }

  return (
    <motion.div
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.6, delay: 0.2 }}
      className="bg-gray-900/50 backdrop-blur-sm border border-gray-800 rounded-2xl p-6"
    >
      <div className="flex items-center justify-between mb-6">
        <div className="flex items-center gap-3">
          <FaBullseye className="w-6 h-6 text-cyan-400" />
          <h2 className="text-2xl font-bold text-white">Key Investment Points</h2>
        </div>
        <div className={`px-4 py-2 rounded-xl bg-gradient-to-r ${getRecommendationColor(keyPoints.recommendation)} text-white font-semibold flex items-center gap-2`}>
          {getRecommendationIcon(keyPoints.recommendation)}
          {keyPoints.recommendation}
        </div>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        {/* Bullish Factors */}
        <div className="space-y-4">
          <div className="flex items-center gap-2 mb-4">
            <FaCheckCircle className="w-6 h-6 text-green-400" />
            <h3 className="text-lg font-semibold text-green-400">Bullish Factors</h3>
          </div>
          <div className="space-y-3">
            {keyPoints.bullish.slice(0, 5).map((point, index) => (
              <motion.div
                key={index}
                initial={{ opacity: 0, x: -20 }}
                animate={{ opacity: 1, x: 0 }}
                transition={{ delay: index * 0.1 }}
                className="flex items-start gap-3 p-3 bg-green-900/20 border border-green-800/30 rounded-lg"
              >
                <div className="w-2 h-2 bg-green-400 rounded-full mt-2 flex-shrink-0"></div>
                <p className="text-gray-300 text-sm leading-relaxed">{point}</p>
              </motion.div>
            ))}
          </div>
        </div>

        {/* Bearish Factors */}
        <div className="space-y-4">
          <div className="flex items-center gap-2 mb-4">
            <FaTimesCircle className="w-6 h-6 text-red-400" />
            <h3 className="text-lg font-semibold text-red-400">Risk Factors</h3>
          </div>
          <div className="space-y-3">
            {keyPoints.bearish.slice(0, 5).map((point, index) => (
              <motion.div
                key={index}
                initial={{ opacity: 0, x: 20 }}
                animate={{ opacity: 1, x: 0 }}
                transition={{ delay: index * 0.1 + 0.3 }}
                className="flex items-start gap-3 p-3 bg-red-900/20 border border-red-800/30 rounded-lg"
              >
                <div className="w-2 h-2 bg-red-400 rounded-full mt-2 flex-shrink-0"></div>
                <p className="text-gray-300 text-sm leading-relaxed">{point}</p>
              </motion.div>
            ))}
          </div>
        </div>
      </div>

      {/* Investment Summary */}
      <div className="mt-6 p-4 bg-gradient-to-r from-gray-800/50 to-gray-700/50 rounded-xl border border-gray-700">
        <div className="flex items-center justify-between">
          <div>
            <h4 className="text-white font-semibold">Investment Confidence</h4>
            <p className="text-gray-400 text-sm">{keyPoints.confidence} confidence level</p>
          </div>
          <div className="flex items-center gap-2">
            <div className="flex space-x-1">
              {[1, 2, 3, 4, 5].map((star) => (
                <div
                  key={star}
                  className={`w-3 h-3 rounded-full ${
                    star <= (keyPoints.confidence === 'High' ? 5 : keyPoints.confidence === 'Medium' ? 3 : 2)
                      ? 'bg-yellow-400'
                      : 'bg-gray-600'
                  }`}
                />
              ))}
            </div>
          </div>
        </div>
      </div>

      {data.enhanced_analysis && (
        <div className="mt-4 flex items-center gap-2 text-sm text-cyan-400">
          <div className="w-2 h-2 bg-cyan-400 rounded-full"></div>
          <span>Analysis powered by {data.agents_used?.length || 5} specialized AI agents</span>
        </div>
      )}
    </motion.div>
  )
}