import os
from google.genai import types
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found!")

client = genai.Client(
    api_key=api_key,
    http_options=types.HttpOptions(timeout=60000)
)

def generate_answer(question, context):

    prompt = f"""
    Answer the question using only the context provided below.

    Context:
    {context}

    Question:
    {question}

    If the answer is not available in the context,
    say that you don't have enough information.
    """

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    return response.text
