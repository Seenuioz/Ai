import os
from dotenv import load_dotenv
from openai import OpenAI

# Load .env file
load_dotenv()
print("API KEY:", os.getenv("OPENAI_API_KEY"))


# Get API key
api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    raise ValueError("OPENAI_API_KEY is missing")

# Create OpenAI client
client = OpenAI(api_key=api_key)

def get_ai_response(message: str) -> str:
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are a helpful travel assistant."},
                {"role": "user", "content": message}
            ]
        )
        return response.choices[0].message.content

    except Exception as e:
        return f"Error: {str(e)}"