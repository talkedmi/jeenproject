from dotenv import load_dotenv
import os
from pathlib import Path

env_path = Path(__file__).with_name(".env")
load_dotenv(env_path)

print("GEMINI_API_KEY:", bool(os.getenv("GEMINI_API_KEY")))
print("POSTGRES_URL:", bool(os.getenv("POSTGRES_URL")))
print("POSTGRES_URL value:", os.getenv("POSTGRES_URL"))

