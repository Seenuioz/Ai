from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from chatbot import chatbot
from wiki import wiki_service
from travel_logic import planner


app = FastAPI()
import os
from dotenv import load_dotenv
from openai import OpenAI

# Load environment variables
from pathlib import Path
env_path = Path(__file__).parent / ".env"
load_dotenv(dotenv_path=env_path)

# Get API key
api_key = os.getenv("OPENAI_API_KEY")

print("API KEY:", api_key)  # debug

if not api_key:
    raise ValueError("❌ OPENAI_API_KEY is missing")

# Initialize OpenAI
client = OpenAI(api_key=api_key)


class chatbot:
    @staticmethod
    def generate_response(message: str, context: str) -> str:
        try:
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "system", "content": "You are a helpful travel assistant."},
                    {"role": "system", "content": context},
                    {"role": "user", "content": message}
                ]
            )

            return response.choices[0].message.content

        except Exception as e:
            return f"Error: {str(e)}"