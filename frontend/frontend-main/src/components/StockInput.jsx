import { motion } from 'framer-motion'
import { useState, useRef, useEffect } from 'react'
import { FiSearch, FiSend } from 'react-icons/fi'

export default function StockInput({ onSubmit }) {
  const [symbol, setSymbol] = useState('')
  const [isFocused, setIsFocused] = useState(false)
  const inputRef = useRef(null)
  const examples = ['AAPL', 'MSFT', 'GOOGL', 'AMZN', 'TSLA']
  const [currentExample, setCurrentExample] = useState(0)

  // Cycle through example symbols
  useEffect(() => {
    if (!isFocused || symbol) return
    
    const interval = setInterval(() => {
      setCurrentExample((prev) => (prev + 1) % examples.length)
    }, 2000)
    
    return () => clearInterval(interval)
  }, [isFocused, symbol])

  const handleSubmit = (e) => {
    e.preventDefault()
    if (!symbol.trim()) return
    onSubmit(symbol.trim().toUpperCase())
  }

  return (
    <motion.form 
      onSubmit={handleSubmit}
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ delay: 0.3 }}
      className="relative max-w-2xl mx-auto"
    >
      {/* Holographic glow effect */}
      <div className={`absolute -inset-0.5 rounded-xl bg-gradient-to-r from-cyan-500/30 to-green-500/30 blur-md opacity-0 transition-opacity duration-300 ${isFocused ? 'opacity-100' : ''}`}></div>
      
      <div className="relative flex items-center bg-gray-900/50 backdrop-blur-sm rounded-xl border border-gray-800 overflow-hidden">
        <div className="pl-4 text-cyan-400">
          <FiSearch size={20} />
        </div>
        
        <input
          ref={inputRef}
          type="text"
          value={symbol}
          onChange={(e) => setSymbol(e.target.value)}
          onFocus={() => setIsFocused(true)}
          onBlur={() => setIsFocused(false)}
          className="flex-1 bg-transparent py-4 px-4 text-white placeholder-gray-500 outline-none"
          placeholder={!symbol && !isFocused ? "Search stock symbol..." : examples[currentExample]}
        />
        
        <div className="flex items-center pr-2">
          <motion.button
            type="submit"
            whileTap={{ scale: 0.95 }}
            whileHover={{ scale: 1.05 }}
            className={`p-2 rounded-lg ${symbol ? 'bg-cyan-600 text-white' : 'bg-gray-800 text-gray-500'}`}
            disabled={!symbol}
          >
            <FiSend size={18} />
          </motion.button>
        </div>
      </div>
      
      {/* Micro-interaction indicator */}
      <motion.div 
        initial={{ width: 0 }}
        animate={{ width: isFocused ? '100%' : 0 }}
        transition={{ duration: 0.3 }}
        className="h-0.5 bg-cyan-400 mt-1 mx-auto"
      />
    </motion.form>
  )
}