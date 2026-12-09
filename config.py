import os
from pathlib import Path

from dotenv import load_dotenv


load_dotenv(Path.cwd() / ".env")
load_dotenv(Path(__file__).resolve().with_name(".env"), override=False)

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")
MISTRAL_API_KEY = os.getenv("MISTRAL_API_KEY", "")
GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")