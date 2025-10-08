from crewai import Task

def create_company_analysis_task(company_research_agent):
    """Creates the company analysis and peer comparison task"""
    return Task(
        description="""Conduct comprehensive company research and peer analysis for {stock_symbol}:

        REQUIRED ANALYSIS COMPONENTS:
        1. **Company Profile & Summary**:
           - Fetch detailed company information using company_analysis_tool
           - Business description, sector, industry classification
           - Key statistics: employees, founded date, headquarters
           - Recent developments and strategic initiatives

        2. **Industry Context & Positioning**:
           - Industry overview and growth prospects
           - Market dynamics and competitive landscape
           - Regulatory environment and key trends
           - Company's market share and positioning

        3. **Peer Comparison Analysis**:
           - Identify and analyze 3-5 direct competitors
           - Compare financial metrics: P/E, P/B, ROE, profit margins
           - Market cap and scale comparison
           - Growth rates and profitability benchmarking
           - Competitive advantages analysis

        4. **Key Investment Points Generation**:
           - Extract top 3-5 bullish factors (growth drivers, advantages)
           - Identify top 3-5 bearish factors (risks, challenges)
           - Key catalysts for future performance
           - Unique value proposition vs peers

        DELIVERABLES:
        - Structured company overview with key facts
        - Peer comparison table with metrics
        - Investment highlights (bullish/bearish/neutral points)
        - Industry context and competitive positioning
        """,
        expected_output="""Comprehensive company research report containing:
        
        **COMPANY PROFILE**:
        - Business overview and key operations
        - Industry and sector classification
        - Company statistics and key facts
        
        **PEER COMPARISON TABLE**:
        - Direct competitors with financial metrics
        - Relative positioning analysis
        - Competitive advantages assessment
        
        **KEY INVESTMENT POINTS**:
        - Bullish Factors: [3-5 specific growth drivers and advantages]
        - Bearish Factors: [3-5 specific risks and challenges] 
        - Neutral Factors: [Key considerations and market dynamics]
        
        **INDUSTRY OVERVIEW**:
        - Market dynamics and growth prospects
        - Competitive landscape summary
        - Regulatory and trend analysis
        """,
        agent=company_research_agent
    )

def create_technical_analysis_task(technical_analyst_agent):
    """Creates the enhanced technical analysis task"""
    return Task(
        description="""Perform comprehensive technical analysis on {stock_symbol}:

        REQUIRED TECHNICAL ANALYSIS:
        1. **Historical Data & Trend Analysis**:
           - Fetch 13+ months of historical data using technical_analysis_tool
           - Analyze primary trend using SMA(20, 50, 200) alignment
           - Identify trend strength and direction

        2. **Momentum Indicators Analysis**:
           - RSI analysis (14-period): overbought/oversold conditions
           - MACD analysis: line vs signal crossovers, histogram strength
           - Momentum divergences and confirmations

        3. **Support & Resistance Levels**:
           - Identify key support and resistance levels
           - Recent highs and lows (20-day, 52-week)
           - Technical breakout/breakdown levels

        4. **Volume Analysis**:
           - Volume trends and patterns
           - Volume confirmation of price movements
           - Average volume vs current volume analysis

        5. **Risk Management & Trading Strategy**:
           - Specific entry points with justification
           - Stop-loss levels for risk management
           - Take-profit targets and risk-reward ratios
           - Position sizing recommendations

        MUST use technical_analysis_tool for all calculations and data.
        """,
        expected_output="""Detailed technical analysis report including:
        
        **TREND ANALYSIS**:
        - Primary trend direction and strength
        - Moving average alignment and signals
        - Trend reversal or continuation signals
        
        **MOMENTUM INDICATORS**:
        - RSI reading and interpretation (overbought/oversold)
        - MACD signals and crossovers
        - Momentum divergences or confirmations
        
        **KEY TECHNICAL LEVELS**:
        - Support levels: $[specific prices]
        - Resistance levels: $[specific prices]
        - Breakout/breakdown levels to watch
        
        **TRADING STRATEGY**:
        - Entry signals: $[specific price levels] 
        - Stop-loss: $[risk management levels]
        - Take-profit: $[target levels]
        - Risk-reward ratio analysis
        
        **VOLUME & VOLATILITY**:
        - Volume pattern analysis
        - Volatility assessment
        - Market structure evaluation
        """,
        agent=technical_analyst_agent
    )

def create_fundamental_analysis_task(fundamental_analyst_agent):
    """Creates the fundamental analysis task"""
    return Task(
        description="""Conduct thorough fundamental analysis of {stock_symbol}:

        REQUIRED FUNDAMENTAL ANALYSIS:
        1. **Financial Health Assessment**:
           - Revenue growth trends and quality
           - Profitability metrics (gross, operating, net margins)
           - Return metrics (ROE, ROA, ROIC)
           - Cash flow generation and quality

        2. **Balance Sheet Analysis**:
           - Debt levels and leverage ratios
           - Liquidity ratios (current, quick ratio)
           - Asset efficiency and turnover ratios
           - Working capital management

        3. **Valuation Analysis**:
           - P/E ratio vs industry and historical averages
           - Multiple valuation metrics (P/B, P/S, EV/EBITDA)
           - PEG ratio for growth-adjusted valuation
           - Dividend analysis if applicable

        4. **Growth & Quality Assessment**:
           - Historical and projected growth rates
           - Earnings quality and sustainability
           - Competitive positioning and moats
           - Management effectiveness

        5. **Investment Thesis Development**:
           - Bull case scenario with catalysts
           - Bear case scenario with risks
           - Fair value estimation
           - Investment recommendation with rationale

        Use stock_data_tool for financial data and metrics.
        """,
        expected_output="""Comprehensive fundamental analysis report:
        
        **FINANCIAL HEALTH SCORECARD**:
        - Revenue growth: [rate and trend analysis]
        - Profitability: [margin analysis and trends]
        - Returns: [ROE, ROA, ROIC assessment]
        - Cash flow: [generation and quality metrics]
        
        **BALANCE SHEET STRENGTH**:
        - Debt analysis: [leverage ratios and trends]
        - Liquidity: [current and quick ratios]
        - Asset efficiency: [turnover and utilization]
        
        **VALUATION ASSESSMENT**:
        - Current valuation: [P/E, P/B, EV/EBITDA]
        - Relative valuation: [vs industry/peers]
        - Growth-adjusted metrics: [PEG analysis]
        - Fair value estimate: $[target price]
        
        **INVESTMENT THESIS**:
        - Bull Case: [key growth drivers and catalysts]
        - Bear Case: [main risks and challenges]
        - Recommendation: [Strong Buy/Buy/Hold/Sell/Strong Sell]
        - Price Target: $[specific target with timeframe]
        - Key Risks: [primary concerns for investors]
        """,
        agent=fundamental_analyst_agent,
        context=[]  # Will be populated with previous task results
    )

def create_risk_assessment_task(risk_analyst_agent):
    """Creates the risk assessment task"""
    return Task(
        description="""Evaluate comprehensive investment risks for {stock_symbol}:

        REQUIRED RISK ANALYSIS:
        1. **Market Risk Assessment**:
           - Beta calculation and market correlation
           - Historical volatility analysis
           - Sector and systematic risk factors
           - Market sensitivity and cyclicality

        2. **Liquidity Risk Evaluation**:
           - Trading volume and liquidity metrics
           - Bid-ask spreads and market depth
           - Position liquidation timeline
           - Market impact considerations

        3. **Company-Specific Risk Analysis**:
           - Business model risks and vulnerabilities
           - Financial leverage and credit risk
           - Operational and competitive risks
           - Management and governance risks

        4. **Scenario Analysis & Stress Testing**:
           - Bull case scenario (upside potential)
           - Base case scenario (expected outcome)
           - Bear case scenario (downside risks)
           - Black swan event considerations

        5. **Risk Management Recommendations**:
           - Optimal position sizing
           - Stop-loss and risk budget guidelines
           - Portfolio diversification impact
           - Hedging strategies if applicable

        Use both technical_analysis_tool and stock_data_tool for risk metrics.
        """,
        expected_output="""Comprehensive risk assessment report:
        
        **MARKET RISK PROFILE**:
        - Beta: [market sensitivity coefficient]
        - Volatility: [annualized volatility percentage]
        - Correlation: [with major indices]
        - Risk Classification: [High/Moderate/Low]
        
        **LIQUIDITY ASSESSMENT**:
        - Daily volume: [average trading volume]
        - Liquidity score: [High/Moderate/Low]
        - Time to liquidate: [days for various position sizes]
        
        **SCENARIO ANALYSIS**:
        - Bull Case: [probability and potential returns]
        - Base Case: [expected scenario and returns]
        - Bear Case: [downside scenario and losses]
        - Maximum Drawdown Risk: [percentage estimate]
        
        **RISK MANAGEMENT FRAMEWORK**:
        - Recommended Position Size: [% of portfolio]
        - Stop-Loss Level: $[specific price level]
        - Risk Budget: [maximum acceptable loss]
        - Diversification Impact: [portfolio considerations]
        
        **KEY RISK FACTORS**:
        - Primary Risks: [top 3-5 specific risk factors]
        - Mitigation Strategies: [specific recommendations]
        - Early Warning Indicators: [metrics to monitor]
        """,
        agent=risk_analyst_agent,
        context=[]  # Will be populated with previous task results
    )

def create_comprehensive_report_task(report_writer_agent):
    """Creates the enhanced comprehensive report generation task"""
    return Task(
        description="""Synthesize all analyses into a comprehensive investment report for {stock_symbol}:

        REPORT SYNTHESIS REQUIREMENTS:
        1. **Executive Summary**:
           - Clear investment recommendation (Strong Buy/Buy/Hold/Sell/Strong Sell)
           - Key investment thesis in 2-3 sentences
           - Price target with timeframe
           - Risk level and suitability

        2. **Company Overview Integration**:
           - Business summary and industry position
           - Key statistics and recent developments
           - Competitive advantages and market position

        3. **Technical Analysis Summary**:
           - Current technical setup and signals
           - Key levels and trading strategy
           - Momentum and trend analysis

        4. **Fundamental Analysis Summary**:
           - Financial health assessment
           - Valuation conclusions
           - Growth prospects and catalysts

        5. **Risk Assessment Summary**:
           - Risk-reward profile
           - Key risk factors and mitigation
           - Position sizing recommendations

        6. **Peer Comparison Summary**:
           - Relative valuation vs competitors
           - Competitive positioning
           - Industry outlook

        7. **Investment Action Plan**:
           - Specific recommendations for investors
           - Entry/exit strategy
           - Key metrics to monitor

        Synthesize insights from company analysis, technical analysis, fundamental analysis, and risk assessment.
        """,
        expected_output="""Professional investment report in structured format:

        # INVESTMENT REPORT: {stock_symbol}
        
        ## EXECUTIVE SUMMARY
        **Investment Recommendation**: [Strong Buy/Buy/Hold/Sell/Strong Sell]
        **Price Target**: $[specific target] ([X]% upside/downside)
        **Investment Horizon**: [timeframe]
        **Risk Level**: [High/Moderate/Low]
        
        ### Key Investment Thesis
        [2-3 sentence summary of primary investment rationale]
        
        ## COMPANY PROFILE
        [Business overview, industry position, key facts]
        
        ## KEY INVESTMENT POINTS
        ### Bullish Factors 🟢
        • [Specific growth driver 1]
        • [Specific advantage 2]
        • [Specific catalyst 3]
        
        ### Bearish Factors 🔴
        • [Specific risk 1]
        • [Specific challenge 2]
        • [Specific headwind 3]
        
        ## PEER COMPARISON
        [Competitive positioning table and analysis]
        
        ## TECHNICAL ANALYSIS
        [Current setup, key levels, trading signals]
        
        ## FUNDAMENTAL ANALYSIS  
        [Financial health, valuation, growth prospects]
        
        ## RISK ASSESSMENT
        [Risk profile, scenarios, management recommendations]
        
        ## INVESTMENT ACTION PLAN
        ### For Investors:
        • Entry Strategy: [specific recommendations]
        • Risk Management: [stop-loss, position sizing]
        • Monitoring: [key metrics and catalysts to watch]
        
        ### Key Dates & Catalysts
        [Upcoming events, earnings, developments to monitor]
        
        ## CONCLUSION
        [Final investment summary and rationale]
        """,
        agent=report_writer_agent,
        context=[],  # Will be populated with all previous task results
        output_file=f"comprehensive_investment_report.md"
    )