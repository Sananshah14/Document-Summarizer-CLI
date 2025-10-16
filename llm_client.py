import os
import google.generativeai as genai
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

def summarize_text(text: str) -> str:
    model = genai.GenerativeModel("gemini-2.5-flash")
    response = model.generate_content(f"Summarize this text:\n{text}")
    return response.text.strip()