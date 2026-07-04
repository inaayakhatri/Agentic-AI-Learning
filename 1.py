import os
from dotenv import load_dotenv  # lets us read variables from a .env file
from google import genai
from typing import List, Dict

# Load environment variables from a .env file in the same folder as this script
load_dotenv()

# Read the API key that load_dotenv() just pulled in from .env
api_key = os.getenv("GEMINI_API_KEY")

# Fail early with a clear message if the key wasn't found, instead of a
# confusing error later when the API call is made
if not api_key:
    raise ValueError(
        "GEMINI_API_KEY not found. Make sure you have a .env file "
        "with GEMINI_API_KEY=your_key_here in this project folder."
    )

# The genai client also reads from the GEMINI_API_KEY env var automatically,
# but since we already loaded it above via dotenv, it's available here
os.environ["GEMINI_API_KEY"] = api_key

# Create the Gemini client
client = genai.Client()

def generate_response(prompt: str) -> str:
    """Send a prompt to the Gemini model and return its text response."""
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
    )
    return response.text # type: ignore

# Replaces Colab's input() widget — this works the same way in a normal
# terminal, VS Code included
what_to_help_with = input("What do you need help with? ")

# Call the helper function and get the model's answer
response = generate_response(what_to_help_with)

# Print the result to the terminal
print(response)