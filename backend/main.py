from dotenv import load_dotenv
import os
import requests
import ssl
from pathlib import Path
from crewai import Agent, Task, Crew, Process, LLM
from tools.financial_tools import YFinanceStockTool
import litellm
import traceback

# Load environment variables first
env_path = Path('.') / '.env'
load_dotenv(dotenv_path=env_path)

# SSL Configuration (temporary fix)
ssl._create_default_https_context = ssl._create_unverified_context

# Verify API Key
if not os.getenv("SAMBANOVA_API_KEY"):
    raise ValueError("SAMBANOVA_API_KEY not found in environment!")

# LiteLLM Configuration
os.environ['LITELLM_LOG'] = 'DEBUG'  # Replace deprecated set_verbose

# Validate all required environment variables
# SAMBANOVA_AI_MODEL_ENDPOINT is used by LiteLLM for the 'sambanova' provider
required_env_vars = ["SAMBANOVA_API_KEY", "SAMBANOVA_BASE_URL", "SAMBANOVA_AI_MODEL_NAME", "SAMBANOVA_AI_MODEL_ENDPOINT"]
for var in required_env_vars:
    if not os.getenv(var):
        raise ValueError(f"{var} not found in environment!")

# Update API configurations to use environment variables
SAMBANOVA_BASE_URL_FOR_LLM = os.getenv("SAMBANOVA_BASE_URL")
SAMBANOVA_MODEL_NAME_FOR_LLM = os.getenv("SAMBANOVA_AI_MODEL_NAME") # This is the model name for the payload
SAMBANOVA_ENDPOINT_PATH_FOR_LLM = os.getenv("SAMBANOVA_AI_MODEL_ENDPOINT") # This is the path like /v1/chat/completions

# Construct the full API endpoint for LiteLLM
if SAMBANOVA_BASE_URL_FOR_LLM.endswith('/') and SAMBANOVA_ENDPOINT_PATH_FOR_LLM.startswith('/'):
    full_api_url = SAMBANOVA_BASE_URL_FOR_LLM[:-1] + SAMBANOVA_ENDPOINT_PATH_FOR_LLM
elif not SAMBANOVA_BASE_URL_FOR_LLM.endswith('/') and not SAMBANOVA_ENDPOINT_PATH_FOR_LLM.startswith('/'):
    full_api_url = SAMBANOVA_BASE_URL_FOR_LLM + '/' + SAMBANOVA_ENDPOINT_PATH_FOR_LLM
else:
    full_api_url = SAMBANOVA_BASE_URL_FOR_LLM + SAMBANOVA_ENDPOINT_PATH_FOR_LLM

print(f"[DEBUG] Full API URL for LiteLLM: {full_api_url}")
print(f"[DEBUG] Model for LiteLLM payload: {SAMBANOVA_MODEL_NAME_FOR_LLM}")
print(f"[DEBUG] API Key being used (first 5 chars): {os.getenv('SAMBANOVA_API_KEY')[:5]}...")

# SambaNova API Configuration (Verify these with official documentation)
# API_VERSION = "2024-05-01"  # Likely not needed for LiteLLM/SambaNova

# Initialize LLM with verified parameters
llm = LLM(
    model=SAMBANOVA_MODEL_NAME_FOR_LLM, # Model name for the payload
    api_key=os.getenv("SAMBANOVA_API_KEY"), # Still provide API key
    # base_url is effectively set via litellm_kwargs.api_base, so we can comment it out here
    # base_url=SAMBANOVA_BASE_URL_FOR_LLM, 
    custom_llm_provider="sambanova", # Still useful for LiteLLM to know the provider type
    headers={ # Headers might be overridden by litellm_kwargs or used by LiteLLM to construct its own
        "Authorization": f"Bearer {os.getenv('SAMBANOVA_API_KEY')}"
    },
    litellm_kwargs={
        "api_base": full_api_url,  # Explicitly set the full URL for the API call
        "stream": False,
        "timeout": 60,
        "verbose": True, # Enable LiteLLM's own verbose logging
        # Ensure LiteLLM uses the correct headers if the top-level headers arg isn't sufficient
        "headers": { 
            "Authorization": f"Bearer {os.getenv('SAMBANOVA_API_KEY')}"
        }
    }
)

# Initialize financial tool
stock_tool = YFinanceStockTool()

# Agent Definitions
stock_analysis_agent = Agent(
    role="Wall Street Financial Analyst",
    goal="Analyze {stock_symbol} stock using real-time data", # Changed {symbol} to {stock_symbol}
    backstory="Seasoned analyst focused on data-driven insights.",
    llm=llm,
    tools=[stock_tool],
    verbose=True
)

report_writer_agent = Agent(
    role="Financial Report Specialist",
    goal="Create professional investment reports",
    backstory="Expert in institutional-grade financial reporting.",
    llm=llm,
    verbose=True
)

# Task Definitions
analysis_task = Task(
    description="Analyze {stock_symbol} using stock_data_tool. Cover: "
    "1. Latest Price & Date | "
    "2. 52-Week High/Low | "
    "3. Financials (Market Cap, P/E) | "
    "4. Analyst Rating. "
    "MUST use the tool for live data.",
    expected_output="Comprehensive analysis with real-time metrics.",
    agent=stock_analysis_agent
)

report_task = Task(
    description="Transform analysis into professional report. Include: "
    "Executive Summary, Key Metrics Table, Risk Assessment, Future Outlook.",
    expected_output="Polished markdown report with structured insights.",
    agent=report_writer_agent
)

# Crew Setup
crew = Crew(
    agents=[stock_analysis_agent, report_writer_agent],
    tasks=[analysis_task, report_task],
    process=Process.sequential,
    verbose=True
)

# Execute analysis
try:
    # Prompt user for stock symbol
    stock_symbol_input = input("Please enter the stock symbol you want to analyze (e.g., AAPL, MSFT): ").strip().upper()
    if not stock_symbol_input:
        print("No stock symbol entered. Exiting.")
        exit()

    print(f"\\nKicking off the crew for {stock_symbol_input}...\\n")
    result = crew.kickoff(inputs={"stock_symbol": stock_symbol_input}) # Use user input
    print("\\\\nFinal Report:\\\\n")
    print(result) # This will print the CrewOutput object's string representation
    
    # Add error handling for file operations
    try:
        with open("stock_report.md", "w", encoding='utf-8') as f:
            # CrewOutput object might have a .raw attribute for the string,
            # or convert directly to string.
            if hasattr(result, 'raw') and isinstance(result.raw, str):
                f.write(result.raw)
            elif isinstance(result, str): # Should not happen based on error, but good check
                 f.write(result)
            else:
                # Fallback to converting the whole object to string,
                # or accessing a known attribute if .raw isn't it.
                # Based on the console output, str(result) should give the report.
                f.write(str(result))
        print(f"\\nReport successfully saved to stock_report.md")
    except IOError as io_err:
        print(f"File write error: {io_err}")
    except Exception as e_write:
        print(f"An unexpected error occurred while writing the file: {e_write}")
        print(f"Type of result object: {type(result)}")
        # If you have a specific way CrewAI recommends to get the string, use that.
        # For now, we're trying common ways.
        
except Exception as e:
    print(f"\nError during execution: {str(e)}")
    traceback.print_exc()
    print("Verify with SambaNova:")
    print(f"- Model Name in Payload: {SAMBANOVA_MODEL_NAME_FOR_LLM}")
    print(f"- API Base URL: {SAMBANOVA_BASE_URL_FOR_LLM}")
    print(f"- API Endpoint Path (from env): {os.getenv('SAMBANOVA_AI_MODEL_ENDPOINT')}")
    print("- Account Permissions")