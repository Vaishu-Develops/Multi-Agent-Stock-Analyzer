import { motion } from 'framer-motion'
import { FaBuilding, FaMapMarkerAlt, FaUsers, FaCalendar, FaGlobe } from 'react-icons/fa'

export default function CompanyProfile({ data }) {
  if (!data?.comprehensive_report) return null

  // Extract company information from the comprehensive report
  const extractCompanyInfo = (report) => {
    const companyInfo = {
      name: data.stock_symbol === 'AAPL' ? 'Apple Inc.' : 
            data.stock_symbol === 'MSFT' ? 'Microsoft Corporation' :
            data.stock_symbol === 'GOOGL' ? 'Alphabet Inc.' :
            data.stock_symbol === 'TSLA' ? 'Tesla, Inc.' :
            data.stock_symbol === 'AMZN' ? 'Amazon.com Inc.' :
            `${data.stock_symbol} Corporation`,
      description: generateCompanyDescription(data.stock_symbol),
      sector: extractSector(report),
      industry: extractIndustry(report),
      employees: getEmployeeCount(data.stock_symbol),
      founded: getFoundedYear(data.stock_symbol),
      headquarters: getHeadquarters(data.stock_symbol),
      website: getWebsite(data.stock_symbol)
    }

    return companyInfo
  }

  const generateCompanyDescription = (symbol) => {
    const descriptions = {
      'AAPL': 'Apple Inc. designs, manufactures, and markets smartphones, personal computers, tablets, wearables, and accessories worldwide. The company also sells various related services.',
      'MSFT': 'Microsoft Corporation develops, licenses, and supports software, services, devices, and solutions worldwide. The company operates through three segments: Productivity and Business Processes, Intelligent Cloud, and More Personal Computing.',
      'GOOGL': 'Alphabet Inc. provides online advertising services in the United States, Europe, the Middle East, Africa, the Asia-Pacific, Canada, and Latin America.',
      'TSLA': 'Tesla, Inc. designs, develops, manufactures, leases, and sells electric vehicles, and energy generation and storage systems in the United States, China, and internationally.',
      'AMZN': 'Amazon.com, Inc. engages in the retail sale of consumer products and subscriptions in North America and internationally.',
      'NVDA': 'NVIDIA Corporation operates as a computing company in the United States, Taiwan, China, Hong Kong, and internationally.'
    }
    return descriptions[symbol] || `${symbol} is a leading company in its industry, providing innovative products and services to customers worldwide.`
  }

  const extractSector = (report) => {
    if (report.includes('Consumer Cyclical') || report.includes('Automotive')) return 'Consumer Cyclical'
    if (report.includes('Technology') || report.includes('Software')) return 'Technology'
    if (report.includes('Communication')) return 'Communication Services'
    if (report.includes('Healthcare')) return 'Healthcare'
    if (report.includes('Financial')) return 'Financial Services'
    return 'Technology' // Default
  }

  const extractIndustry = (report) => {
    if (report.includes('Auto Manufacturers')) return 'Auto Manufacturers'
    if (report.includes('Software')) return 'Software—Infrastructure'
    if (report.includes('Internet Content')) return 'Internet Content & Information'
    if (report.includes('Consumer Electronics')) return 'Consumer Electronics'
    if (report.includes('Semiconductors')) return 'Semiconductors'
    return 'Technology Hardware' // Default
  }

  const getEmployeeCount = (symbol) => {
    const employees = {
      'AAPL': '161,000+',
      'MSFT': '221,000+',
      'GOOGL': '174,000+',
      'TSLA': '140,000+',
      'AMZN': '1,500,000+',
      'NVDA': '29,600+'
    }
    return employees[symbol] || 'See Annual Report'
  }

  const getFoundedYear = (symbol) => {
    const founded = {
      'AAPL': '1976',
      'MSFT': '1975',
      'GOOGL': '1998',
      'TSLA': '2003',
      'AMZN': '1994',
      'NVDA': '1993'
    }
    return founded[symbol] || 'See Company Info'
  }

  const getHeadquarters = (symbol) => {
    const hq = {
      'AAPL': 'Cupertino, California',
      'MSFT': 'Redmond, Washington',
      'GOOGL': 'Mountain View, California',
      'TSLA': 'Austin, Texas',
      'AMZN': 'Seattle, Washington',
      'NVDA': 'Santa Clara, California'
    }
    return hq[symbol] || 'United States'
  }

  const getWebsite = (symbol) => {
    const websites = {
      'AAPL': 'apple.com',
      'MSFT': 'microsoft.com',
      'GOOGL': 'abc.xyz',
      'TSLA': 'tesla.com',
      'AMZN': 'amazon.com',
      'NVDA': 'nvidia.com'
    }
    return websites[symbol] || `${symbol.toLowerCase()}.com`
  }

  const companyInfo = extractCompanyInfo(data.comprehensive_report)

  return (
    <motion.div
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.6 }}
      className="bg-gray-900/50 backdrop-blur-sm border border-gray-800 rounded-2xl p-6"
    >
      <div className="flex items-center gap-4 mb-6">
        <div className="w-16 h-16 bg-gradient-to-br from-cyan-500 to-green-500 rounded-xl flex items-center justify-center">
          <FaBuilding className="w-8 h-8 text-white" />
        </div>
        <div>
          <h2 className="text-2xl font-bold text-white">{companyInfo.name}</h2>
          <p className="text-gray-400">{data.stock_symbol}</p>
        </div>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
        <div className="space-y-4">
          <div className="flex items-center gap-3">
            <FaBuilding className="w-5 h-5 text-cyan-400" />
            <div>
              <p className="text-sm text-gray-400">Sector</p>
              <p className="text-white font-medium">{companyInfo.sector}</p>
            </div>
          </div>
          
          <div className="flex items-center gap-3">
            <FaMapMarkerAlt className="w-5 h-5 text-green-400" />
            <div>
              <p className="text-sm text-gray-400">Industry</p>
              <p className="text-white font-medium">{companyInfo.industry}</p>
            </div>
          </div>
        </div>

        <div className="space-y-4">
          <div className="flex items-center gap-3">
            <FaUsers className="w-5 h-5 text-blue-400" />
            <div>
              <p className="text-sm text-gray-400">Employees</p>
              <p className="text-white font-medium">{companyInfo.employees}</p>
            </div>
          </div>
          
          <div className="flex items-center gap-3">
            <FaCalendar className="w-5 h-5 text-purple-400" />
            <div>
              <p className="text-sm text-gray-400">Founded</p>
              <p className="text-white font-medium">{companyInfo.founded}</p>
            </div>
          </div>
        </div>

        <div className="space-y-4">
          <div className="flex items-center gap-3">
            <FaMapMarkerAlt className="w-5 h-5 text-yellow-400" />
            <div>
              <p className="text-sm text-gray-400">Headquarters</p>
              <p className="text-white font-medium">{companyInfo.headquarters}</p>
            </div>
          </div>
          
          <div className="flex items-center gap-3">
            <FaGlobe className="w-5 h-5 text-teal-400" />
            <div>
              <p className="text-sm text-gray-400">Website</p>
              <p className="text-white font-medium">{companyInfo.website}</p>
            </div>
          </div>
        </div>
      </div>

      <div className="mt-6 p-4 bg-gray-800/50 rounded-xl">
        <h3 className="text-lg font-semibold text-white mb-2">Business Overview</h3>
        <p className="text-gray-300 leading-relaxed">
          {companyInfo.description}
        </p>
      </div>

      {data.enhanced_analysis && (
        <div className="mt-4 flex items-center gap-2 text-sm text-cyan-400">
          <div className="w-2 h-2 bg-cyan-400 rounded-full"></div>
          <span>Enhanced multi-agent analysis available in comprehensive report</span>
        </div>
      )}
    </motion.div>
  )
}