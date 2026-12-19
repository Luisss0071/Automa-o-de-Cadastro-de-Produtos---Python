import os
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()

APP_EMAIL = os.getenv("APP_EMAIL", "")
APP_PASSWORD = os.getenv("APP_PASSWORD", "")

BASE_DIR = Path(__file__).resolve().parent
CSV_FILE_PATH = BASE_DIR / "data" / "produtos.csv"

SYSTEM_LINK = "https://dlp.hashtagtreinamentos.com/python/intensivao/login"

EMAIL_FIELD_POSITION = (964, 360)
FIRST_FIELD_REGISTER_POSITION = (955, 245)

PAUSE_INITIAL = 0.5
PAUSE_FAST = 0.1
PAUSE_LOADING = 5
