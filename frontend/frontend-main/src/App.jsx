import { useEffect, useState, useRef } from 'react'
import { motion, AnimatePresence } from 'framer-motion'
import { useMediaQuery } from 'react-responsive'
import StockInput from './components/StockInput'
import ExecutiveSummary from './components/ExecutiveSummary'
import KeyMetrics from './components/KeyMetrics'
import RiskAssessment from './components/RiskAssessment'
import FutureOutlook from './components/FutureOutlook'
import AIVisualization from './components/AIVisualization'
import LoadingIndicator from './components/LoadingIndicator'
import SEOHead from './components/SEOHead'
import FAQ from './components/FAQ'
import PerformanceOptimizer from './components/PerformanceOptimizer'
import { SkeletonCard, SkeletonMetrics } from './components/SkeletonLoader'
import CompanyProfile from './components/CompanyProfile'
import KeyInvestmentPoints from './components/KeyInvestmentPoints'
import PeerComparison from './components/PeerComparison'
import TechnicalAnalysis from './components/TechnicalAnalysis'
import ComprehensiveReport from './components/ComprehensiveReport'
import StockChart from './components/StockChart'
import useStore from './store/store'

export default function App() {
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState(null)
  const isMobile = useMediaQuery({ query: '(max-width: 768px)' })
  const containerRef = useRef(null)
  
  const { stockData, setStockData } = useStore()

  const fetchStockData = async (symbol) => {
    setLoading(true)
    setError(null)
    try {
      // Use enhanced multi-agent analysis API
      const response = await fetch('http://localhost:8000/analyze-stock', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ 
          symbol,
          analysis_type: 'comprehensive'
        }),
      });

      if (!response.ok) {
        throw new Error(`API Error: ${response.status}`);
      }

      const data = await response.json();
      
      // Transform the enhanced API response for existing components
      const transformedData = {
        ...data,
        // Extract key metrics from comprehensive report for backwards compatibility
        symbol: data.stock_symbol,
        company: data.stock_symbol, // Will be enhanced with actual company name from analysis
        latest_price: data.chart_data?.summary?.current_price || 0,
        price_change: data.chart_data?.summary?.price_change || 0,
        price_change_percent: data.chart_data?.summary?.price_change_percent || 0,
        high_52w: data.chart_data?.summary?.high_52w || 0,
        low_52w: data.chart_data?.summary?.low_52w || 0,
        market_cap: 'Available in Report',
        pe_ratio: 'Available in Report',
        // Enhanced data
        enhanced_analysis: true,
        agents_used: data.agents_used || [],
        analysis_timestamp: data.analysis_timestamp,
        chart_data: data.chart_data || {}
      };
      
      setStockData(transformedData)
    } catch (err) {
      setError(err.message || 'Failed to fetch stock data')
      console.error('API Error:', err)
    } finally {
      setLoading(false)
    }
  }

  // Particle effect on mount
  useEffect(() => {
    if (!containerRef.current) return
    
    const container = containerRef.current
    const particles = []
    const particleCount = isMobile ? 30 : 50
    
    for (let i = 0; i < particleCount; i++) {
      const particle = document.createElement('div')
      particle.className = 'absolute rounded-full bg-cyan-500/20'
      particle.style.width = `${Math.random() * 10 + 5}px`
      particle.style.height = particle.style.width
      particle.style.left = `${Math.random() * 100}%`
      particle.style.top = `${Math.random() * 100}%`
      container.appendChild(particle)
      particles.push(particle)
    }
    
    return () => particles.forEach(p => p.remove())
  }, [isMobile])

  // Generate dynamic SEO content based on stock data
  const generateSEOContent = () => {
    if (stockData) {
      return {
        title: `${stockData.company} (${stockData.symbol}) Stock Analysis - AI Financial Analyst`,
        description: `Get comprehensive AI analysis of ${stockData.company} stock. Current price: $${stockData.latest_price?.toFixed(2)}, Market Cap: ${stockData.market_cap}, P/E Ratio: ${stockData.pe_ratio}. Real-time insights and investment recommendations.`,
        keywords: `${stockData.symbol} stock analysis, ${stockData.company} investment, ${stockData.symbol} price prediction, AI stock analysis, financial insights`
      };
    }
    return {};
  };

  const seoContent = generateSEOContent();

  return (
    <div
      ref={containerRef}
      className="min-h-screen bg-deep-space text-white font-sans overflow-x-hidden"
    >
      {/* SEO Head Component */}
      <SEOHead
        {...seoContent}
        stockSymbol={stockData?.symbol}
        stockData={stockData}
      />

      {/* Performance Optimizer */}
      <PerformanceOptimizer />
      {/* Glowing background elements */}
      <div className="fixed inset-0 overflow-hidden pointer-events-none">
        <div className="absolute top-1/4 -left-20 w-96 h-96 rounded-full bg-cyan-500/10 blur-3xl"></div>
        <div className="absolute bottom-1/4 -right-20 w-96 h-96 rounded-full bg-green-500/10 blur-3xl"></div>
      </div>

      <main className="relative z-10 container mx-auto px-4 py-8">
        {/* Header */}
        <header className="mb-8">
          <motion.h1
            initial={{ opacity: 0, y: -20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.5 }}
            className="text-4xl md:text-5xl font-bold bg-gradient-to-r from-cyan-400 to-green-400 bg-clip-text text-transparent"
          >
            AI Financial Analyst
          </motion.h1>
          <motion.p
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            transition={{ delay: 0.2, duration: 0.5 }}
            className="text-gray-400 mt-2"
            role="banner"
          >
            Multi-Agent AI System with Technical Analysis, Fundamental Research, Risk Assessment & Peer Comparison
          </motion.p>
          <motion.div
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            transition={{ delay: 0.4, duration: 0.5 }}
            className="flex flex-wrap gap-2 mt-3"
          >
            {['Company Research', 'Technical Analysis', 'Fundamental Analysis', 'Risk Assessment', 'Peer Comparison'].map((feature, index) => (
              <span
                key={index}
                className="px-3 py-1 bg-gray-800/50 border border-gray-700 rounded-full text-xs text-cyan-400"
              >
                {feature}
              </span>
            ))}
          </motion.div>
        </header>

        {/* Stock Input */}
        <StockInput onSubmit={fetchStockData} />

        {/* Loading State */}
        <AnimatePresence>
          {loading && (
            <motion.div
              initial={{ opacity: 0 }}
              animate={{ opacity: 1 }}
              exit={{ opacity: 0 }}
              className="mt-12 space-y-8"
            >
              <LoadingIndicator />
              <AIVisualization analyzing />

              {/* Skeleton loaders to prevent layout shift */}
              <div className="space-y-8">
                <SkeletonCard />
                <SkeletonMetrics />
                <SkeletonCard />
                <SkeletonCard />
              </div>
            </motion.div>
          )}
        </AnimatePresence>

        {/* Error State */}
        {error && (
          <motion.div 
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            className="mt-8 p-4 bg-red-900/50 border border-red-700 rounded-lg backdrop-blur-sm"
          >
            <p className="text-red-300">{error}</p>
          </motion.div>
        )}

        {/* Data Display */}
        {stockData && !loading && (
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ delay: 0.3 }}
            className="mt-8 space-y-12"
          >
            <AIVisualization />
            
            {/* Enhanced Analysis Components */}
            {stockData.enhanced_analysis && (
              <>
                <CompanyProfile data={stockData} />
                <KeyInvestmentPoints data={stockData} />
                <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
                  <TechnicalAnalysis data={stockData} />
                  <div className="space-y-8">
                    <ExecutiveSummary data={stockData} />
                    <KeyMetrics data={stockData} />
                  </div>
                </div>
                
                {/* Interactive Charts Section */}
                <div className="space-y-6">
                  <h2 className="text-2xl font-bold text-cyan-400 mb-4">Interactive Charts & Technical Analysis</h2>
                  <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
                    <div className="space-y-4">
                      <h3 className="text-lg font-semibold text-white">Price Chart with Moving Averages</h3>
                      <StockChart data={stockData} type="price" />
                    </div>
                    <div className="space-y-4">
                      <h3 className="text-lg font-semibold text-white">Trading Volume</h3>
                      <StockChart data={stockData} type="volume" />
                    </div>
                  </div>
                  <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
                    <div className="space-y-4">
                      <h3 className="text-lg font-semibold text-white">RSI Indicator</h3>
                      <StockChart data={stockData} type="rsi" />
                    </div>
                    <div className="space-y-4">
                      <h3 className="text-lg font-semibold text-white">MACD</h3>
                      <StockChart data={stockData} type="macd" />
                    </div>
                  </div>
                </div>
                
                <PeerComparison data={stockData} />
                <RiskAssessment data={stockData} />
                <FutureOutlook data={stockData} />
                <ComprehensiveReport data={stockData} />
              </>
            )}
            
            {/* Fallback to Original Components */}
            {!stockData.enhanced_analysis && (
              <>
                <ExecutiveSummary data={stockData} />
                <KeyMetrics data={stockData} />
                <RiskAssessment data={stockData} />
                <FutureOutlook data={stockData} />
              </>
            )}
          </motion.div>
        )}

        {/* Empty State */}
        {!stockData && !loading && !error && (
          <motion.div
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            transition={{ delay: 0.5 }}
            className="mt-24 text-center"
          >
            <div className="inline-block p-6 rounded-2xl bg-gray-900/50 backdrop-blur-sm border border-gray-800">
              <h2 className="text-2xl font-semibold text-gray-300">Enter a stock symbol to begin analysis</h2>
              <p className="mt-2 text-gray-500">Try AAPL, MSFT, or GOOGL</p>
            </div>
          </motion.div>
        )}

        {/* FAQ Section - Always visible for SEO */}
        <FAQ />
      </main>

      {/* Live Data Footer */}
      <footer className="fixed bottom-0 left-0 right-0 py-2 px-4 bg-gray-900/80 backdrop-blur-sm border-t border-gray-800 z-20">
        <div className="container mx-auto flex justify-between items-center">
          <div className="flex items-center space-x-2">
            <span className="relative flex h-3 w-3">
              <span className="animate-ping absolute inline-flex h-full w-full rounded-full bg-green-400 opacity-75"></span>
              <span className="relative inline-flex rounded-full h-3 w-3 bg-green-500"></span>
            </span>
            <span className="text-sm text-gray-400">AI SYSTEMS ONLINE</span>
          </div>
          <div className="text-sm text-cyan-400">
            {new Date().toLocaleTimeString()} • {new Date().toLocaleDateString()}
          </div>
        </div>
      </footer>
    </div>
  )
}