import os
import requests
from dotenv import load_dotenv
from pathlib import Path
import json

# Load environment variables
env_path = Path('.') / '.env'
load_dotenv(dotenv_path=env_path)

# Get SambaNova credentials and endpoint from environment variables
api_key = os.getenv("SAMBANOVA_API_KEY")
base_url = os.getenv("SAMBANOVA_BASE_URL")
model_endpoint_path = os.getenv("SAMBANOVA_AI_MODEL_ENDPOINT")

if not all([api_key, base_url, model_endpoint_path]):
    print("Error: Make sure SAMBANOVA_API_KEY, SAMBANOVA_BASE_URL, and SAMBANOVA_AI_MODEL_ENDPOINT are set in your .env file.")
    exit()

# Construct the full URL
# Ensure no double slashes if base_url ends with / and model_endpoint_path starts with /
if base_url.endswith('/') and model_endpoint_path.startswith('/'):
    full_url = base_url[:-1] + model_endpoint_path
elif not base_url.endswith('/') and not model_endpoint_path.startswith('/'):
    full_url = base_url + '/' + model_endpoint_path
else:
    full_url = base_url + model_endpoint_path

# Extract model name from the endpoint path for the payload
# Assumes the model name is the last part of the path after the last '/'
model_name_for_payload = os.getenv("SAMBANOVA_AI_MODEL_NAME", "Llama-4-Maverick-17B-128E-Instruct") # Get model name from env or default

print(f"Attempting to connect to: {full_url}")
print(f"Using API Key (first 5 chars): {api_key[:5]}...")

headers = {
    "Authorization": f"Bearer {api_key}", # Changed to Bearer token
    "Content-Type": "application/json"
}

# Example payload - updated based on the curl example
# Using a simple text message for this test.
payload = {
    "stream": False,  # Set to False for a single response in this test
    "model": model_name_for_payload, 
    "messages": [
        {
            "role": "user",
            "content": [
                {
                    "type": "text",
                    "text": "Hello, what is the capital of France?"
                }
            ]
        }
    ]
}

# For some SambaNova endpoints, the payload might be simpler, like:
# payload = {
#     "instance": "Translate the following English text to French: 'Hello, world!'",
#     "params": {"max_tokens_to_generate": 50}
# }
# CONSULT SAMBANOVA DOCUMENTATION FOR THE CORRECT PAYLOAD STRUCTURE FOR YOUR MODEL ENDPOINT

try:
    print(f"Sending POST request with payload: {json.dumps(payload, indent=2)}")
    response = requests.post(full_url, headers=headers, json=payload, timeout=30) # 30-second timeout

    print(f"Response Status Code: {response.status_code}")
    try:
        print("Response JSON:")
        print(json.dumps(response.json(), indent=2))
    except json.JSONDecodeError:
        print("Response Text (not valid JSON):")
        print(response.text)

except requests.exceptions.RequestException as e:
    print(f"An error occurred during the API request: {e}")