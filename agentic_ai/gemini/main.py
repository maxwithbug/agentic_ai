from dotenv import load_dotenv
from google import genai
import os

load_dotenv()

# Verify the API key is actually loading
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    print("Error: GEMINI_API_KEY not found in environment.")
else:
    client = genai.Client(api_key=api_key)

    try:
        # Using 'gemini-1.5-flash' (standard ID for the new SDK)
        response = client.models.generate_content(
            model="gemini-2.0-flash", contents="Explain how AI works in a few words"
        )
        print(response.text)
    except Exception as e:
        print(f"An error occurred: {e}")
