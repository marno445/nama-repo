import os
from dotenv import load_dotenv

load_dotenv(".env")

MAX_BOT = int(os.getenv("MAX_BOT", "200"))

DEVS = list(map(int, os.getenv("DEVS", "7685009078").split()))

API_ID = int(os.getenv("API_ID", "39930987"))

API_HASH = os.getenv("API_HASH", "544b6baf0fd93a0d2936e5a63bba7052")

BOT_TOKEN = os.getenv("BOT_TOKEN", "8513757580:AAHyFQ5hxf8g0gnfgTNPv1qedb2HBjEuIDs")

OWNER_ID = int(os.getenv("OWNER_ID", "7685009078"))

BLACKLIST_CHAT = list(map(int, os.getenv("BLACKLIST_CHAT", "-1003192483568").split()))

RMBG_API = os.getenv("RMBG_API", "a6qxsmMJ3CsNo7HyxuKGsP1o")

MONGO_URL = os.getenv("MONGO_URL", "mongodb+srv://ekikcuka_db_user:ubot234@cluster0.ycmpew6.mongodb.net/?appName=Cluster0")

LOGS_MAKER_UBOT = int(os.getenv("LOGS_MAKER_UBOT", "-5038474409"))
