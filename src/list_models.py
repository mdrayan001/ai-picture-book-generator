import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import google.generativeai as genai
from config.settings import GEMINI_API_KEY

if not GEMINI_API_KEY:
    print("❌ GEMINI_API_KEY not set in .env file")
    sys.exit(1)

try:
    genai.configure(api_key=GEMINI_API_KEY)
    print("Getting available models...\n")
    
    for model in genai.list_models():
        if "generateContent" in model.supported_generation_methods:
            print(f"✓ {model.name}")
            
except Exception as e:
    print(f"❌ Error: {type(e).__name__}: {str(e)}")
