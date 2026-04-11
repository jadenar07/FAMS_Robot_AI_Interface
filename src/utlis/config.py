import os
from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
DB_PATH = os.getenv("DB_PATH")
PROFANITY_THRESHOLD = float(os.getenv("PROFANITY_THRESHOLD"))
DISTANCE_THRESHOLD = float(os.getenv("DISTANCE_THRESHOLD"))


if not OPENAI_API_KEY:
    raise ValueError("OPENAI_API_KEY is not set in .env file")

if not DB_PATH:
    raise ValueError("DB_PATH is not set in .env file")

if not PROFANITY_THRESHOLD:
    raise ValueError("PROFANITY_THRESHOLD is not set in .env file")

if not DISTANCE_THRESHOLD:
    raise ValueError("DISTANCE_THRESHOLD is not set in .env file")