
import os
from dotenv import load_dotenv
from google import genai

# Load environment variables from .env
load_dotenv()

# Get Gemini API key
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY is missing from .env file")

# Create Gemini client
client = genai.Client(api_key=api_key)


# Function to generate an answer

import time


def generate_answer(question, context):

    prompt = f"""
    You are a helpful AI assistant.

    Answer using only the information in the context.
    If the answer is unavailable, say so.

    Context:
    {context}

    Question:
    {question}

    Answer:
    """

    for attempt in range(3):
        try:
            response = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=prompt
            )

            return response.text

        except Exception as error:
            if attempt == 2:
                raise error

            time.sleep(2 ** attempt)


    return response.text


