import google.generativeai as genai
import os
from dotenv import load_dotenv
load_dotenv()


# Make sure your GEMINI_API_KEY is set in your environment
api_key = os.environ.get("GEMINI_API_KEY")
if not api_key:
    raise ValueError("GEMINI_API_KEY not set")

genai.configure(api_key=api_key)

# List all models available to your API key
for model in genai.list_models():
    print(model.name, model.supported_generation_methods)
