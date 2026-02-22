import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import google.generativeai as genai
from config.settings import GEMINI_API_KEY

# Debug: Check if API key is loaded
print(f"API Key loaded: {bool(GEMINI_API_KEY)}")
print(f"API Key (first 10 chars): {GEMINI_API_KEY[:10] if GEMINI_API_KEY else 'None'}...")

if not GEMINI_API_KEY:
    print("\n⚠️  WARNING: GEMINI_API_KEY is not set!")
    print("Please set the GEMINI_API_KEY environment variable in your .env file")
    sys.exit(1)

try:
    genai.configure(api_key=GEMINI_API_KEY)
    print("✓ API configured successfully")
    
    model = genai.GenerativeModel("gemini-2.0-flash")  # Using available model
    print("✓ Model loaded successfully")
    
    response = model.generate_content("Write a short kids story.")
    print("✓ Response received")
    print(f"\nResponse text:\n{response.text}")
    
except Exception as e:
    print(f"✗ Error occurred: {type(e).__name__}")
    print(f"Error message: {str(e)}")
