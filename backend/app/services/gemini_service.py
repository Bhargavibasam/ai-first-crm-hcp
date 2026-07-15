import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

def chat_with_gemini(message: str):
    try:
        response = client.models.generate_content(
            model="gemini-flash-lite-latest",
            contents=message
        )
        return response.text

    except Exception as e:
        print("Gemini Error:", e)
        return "AI service is temporarily unavailable. Please try again in a moment."