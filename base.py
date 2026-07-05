import os
from dotenv import load_dotenv
from google import genai
from litellm import completion
from typing import List, Dict


def setKey():
    load_dotenv()

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise ValueError(
            "GEMINI_API_KEY not found. Make sure you have a .env file "
            "with GEMINI_API_KEY=your_key_here in this project folder."
        )
    os.environ["GEMINI_API_KEY"] = api_key
    client = genai.Client()
    return client


# Runs once, at import time
setKey()


def generate_response(messages: List[Dict]) -> str:
    """Call LLM to get response"""
    response = completion(
        model="gemini/gemini-2.5-flash",
        messages=messages,
        max_tokens=1024
    )
    return response.choices[0].message.content  # type: ignore