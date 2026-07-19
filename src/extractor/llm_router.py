import os
import json
from dotenv import load_dotenv
from groq import Groq

# Load environment variables
load_dotenv()

# Read API Key
api_key = os.getenv("GROQ_API_KEY")


if not api_key:
    raise ValueError("GROQ_API_KEY not found in .env file")

# Create Groq client
client = Groq(api_key=api_key)


def extract_information(text: str):
    """
    Send text to Groq and return structured JSON.
    """

    prompt = f"""
You are an AI data extraction assistant.

Extract the following information from the text.

Return ONLY raw JSON.

DO NOT wrap the JSON inside markdown.
DO NOT use ```json.
DO NOT explain anything.

Required fields:

{{
    "title": "",
    "company": "",
    "category": "",
    "summary": "",
    "tags": []
}}

Text:

{text}
"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.2
    )

    result = response.choices[0].message.content.strip()

    # Remove markdown fences if the model still returns them
    if result.startswith("```"):
        result = result.replace("```json", "")
        result = result.replace("```", "")
        result = result.strip()

    try:
        return json.loads(result)

    except json.JSONDecodeError:
        return {
            "error": "Groq did not return valid JSON.",
            "raw_response": result
        }


if __name__ == "__main__":

    sample_text = """
Title:
TinyLlama

TinyLlama is an open-source language model developed for efficient inference.

Tags:
AI
LLM
Open Source
"""

    data = extract_information(sample_text)

    print(json.dumps(data, indent=4))