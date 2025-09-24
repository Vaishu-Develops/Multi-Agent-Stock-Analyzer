import { useState } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import { FiChevronDown, FiChevronUp } from 'react-icons/fi';

const FAQ = () => {
  const [openIndex, setOpenIndex] = useState(null);

  const faqs = [
    {
      question: "How does AI stock analysis work?",
      answer: "Our AI financial analyst uses advanced machine learning algorithms and multi-agent systems to analyze real-time market data, financial statements, news sentiment, and technical indicators. The AI processes thousands of data points to provide comprehensive stock analysis and investment recommendations."
    },
    {
      question: "What information does the stock analysis include?",
      answer: "Each analysis includes current stock price, market capitalization, P/E ratio, 52-week high/low, risk assessment, future outlook, executive summary, and AI-generated investment recommendations. We also provide technical analysis and market sentiment insights."
    },
    {
      question: "How accurate are the AI predictions?",
      answer: "Our AI system analyzes historical data and current market conditions to provide insights. While no prediction is 100% accurate, our multi-agent AI approach combines multiple analysis methods to improve reliability. Always conduct your own research before making investment decisions."
    },
    {
      question: "Is the stock data real-time?",
      answer: "Yes, we provide real-time stock data including current prices, market movements, and the latest financial metrics. Our system updates continuously during market hours to ensure you have the most current information."
    },
    {
      question: "Can I analyze any stock symbol?",
      answer: "You can analyze most publicly traded stocks by entering their ticker symbol (e.g., AAPL, MSFT, GOOGL). Our system supports major stock exchanges including NYSE, NASDAQ, and other global markets."
    },
    {
      question: "Is this financial advice?",
      answer: "No, our AI analysis is for informational purposes only and should not be considered as financial advice. Always consult with a qualified financial advisor and conduct your own research before making investment decisions."
    },
    {
      question: "How often is the analysis updated?",
      answer: "Our AI analysis is generated in real-time when you request it, ensuring you get the most current market data and insights. The underlying data sources are updated continuously during market hours."
    },
    {
      question: "What makes this different from other stock analysis tools?",
      answer: "Our platform uses advanced multi-agent AI systems that combine fundamental analysis, technical analysis, sentiment analysis, and market trend prediction in a single comprehensive report. The AI provides human-readable insights with visual data representation."
    }
  ];

  const toggleFAQ = (index) => {
    setOpenIndex(openIndex === index ? null : index);
  };

  return (
    <motion.section
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ delay: 0.8 }}
      className="glass-panel p-6 rounded-2xl mt-12"
      itemScope
      itemType="https://schema.org/FAQPage"
    >
      <h2 className="text-2xl font-semibold text-cyan-400 mb-6">
        Frequently Asked Questions
      </h2>
      
      <div className="space-y-4">
        {faqs.map((faq, index) => (
          <motion.div
            key={index}
            className="border border-gray-800 rounded-lg overflow-hidden"
            itemScope
            itemProp="mainEntity"
            itemType="https://schema.org/Question"
          >
            <button
              onClick={() => toggleFAQ(index)}
              className="w-full px-6 py-4 text-left bg-gray-900/30 hover:bg-gray-900/50 transition-colors flex justify-between items-center"
              aria-expanded={openIndex === index}
            >
              <h3 
                className="font-medium text-white"
                itemProp="name"
              >
                {faq.question}
              </h3>
              {openIndex === index ? (
                <FiChevronUp className="text-cyan-400 flex-shrink-0 ml-4" />
              ) : (
                <FiChevronDown className="text-gray-400 flex-shrink-0 ml-4" />
              )}
            </button>
            
            <AnimatePresence>
              {openIndex === index && (
                <motion.div
                  initial={{ height: 0, opacity: 0 }}
                  animate={{ height: 'auto', opacity: 1 }}
                  exit={{ height: 0, opacity: 0 }}
                  transition={{ duration: 0.3 }}
                  className="overflow-hidden"
                  itemScope
                  itemProp="acceptedAnswer"
                  itemType="https://schema.org/Answer"
                >
                  <div className="px-6 py-4 bg-gray-900/20">
                    <p 
                      className="text-gray-300 leading-relaxed"
                      itemProp="text"
                    >
                      {faq.answer}
                    </p>
                  </div>
                </motion.div>
              )}
            </AnimatePresence>
          </motion.div>
        ))}
      </div>
    </motion.section>
  );
};

export default FAQ;
