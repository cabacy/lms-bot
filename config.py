import os
from dotenv import load_dotenv

load_dotenv()

TG_TOKEN = os.getenv("TG_TOKEN")
ICS_URL = os.getenv("ICS_URL")
MAX_DEADLINES = int(os.getenv("MAX_DEADLINES", "10"))

if not TG_TOKEN or not ICS_URL:
    raise EnvironmentError(
        "❌ Не заданы TG_TOKEN или ICS_URL в файле .env\n"
        "Скопируй .env.example → .env и заполни поля."
    )