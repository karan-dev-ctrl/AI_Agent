import os
from dotenv import load_dotenv
from google import genai

# Load environment variables
load_dotenv()

# Initialize client (auto reads GEMINI_API_KEY)
client = genai.Client()


def ask_llm(prompt: str) -> str:
    try:
        response = client.models.generate_content(
            model="gemini-3-flash-preview",
            contents=prompt
        )
        return response.text
    except Exception as e:
        return f"Error: {e}"