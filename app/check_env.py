
import os
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent

load_dotenv(BASE_DIR / ".env", override=True)

print("DB_USER:", os.getenv("DB_USER"))
print("DB_PASSWORD loaded:", bool(os.getenv("DB_PASSWORD")))
print("DB_HOST:", os.getenv("DB_HOST"))
print("DB_NAME:", os.getenv("DB_NAME"))
