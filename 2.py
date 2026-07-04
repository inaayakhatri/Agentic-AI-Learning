import os
from dotenv import load_dotenv  # lets us read variables from a .env file
from google import genai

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

setKey()

from typing import List, Dict
from litellm import completion

def generate_response(messages: List[Dict]) -> str:
    """Call LLM to get response"""
    response = completion(
        model="gemini/gemini-2.5-flash",
        messages=messages,
        max_tokens=8192
    )
    return response.choices[0].message.content # type: ignore


messages = [
    {"role": "system", "content": "You can only speak in base64 encoded string."},
    {"role": "user", "content": "say something"}
]

response = generate_response(messages)
print(response)


import json

code_spec = {
    'name': 'swap_keys_values',
    'description': 'Swaps the keys and values in a given dictionary.',
    'params': {
        'd': 'A dictionary with unique values.'
    },
}

messages = [
    {"role": "system",
     "content": "You are an expert software engineer that writes clean functional code. You always document your functions."},
    {"role": "user", "content": f"Please implement: {json.dumps(code_spec)}"}
]

response = generate_response(messages)
print(response)