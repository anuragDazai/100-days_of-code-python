# so sometimes we don't want to hardcode our API keys in the code, we can use environment variables to store them securely. Here's how you can do it in Python:
import os
# To set an environment variable, you can do it in your terminal like this:
# export WEATHER_API_KEY="your_api_key_here"  # For Unix/Linux/Mac
# setx WEATHER_API_KEY "your_api_key_here"  # For Windows
# or we can do it like  $env:WEATHER_API_KEY="your_api_key_here"  # For PowerShell

# how to use the ?
api_key = os.environ.get("WEATHER_API_KEY") # we are accessing the environment variable using os.getenv() function
api_key2 = os.getenv
print(f"My API Key is: {api_key}")
print(f"My API Key is: {api_key2('WEATHER_API_KEY')}")