import os

API_ID = int(os.getenv("API_ID",  "22272153"))
API_HASH = os.getenv("API_HASH", "2d72dcd22607dfe27bc33f23496c1009")
BOT_TOKEN = os.getenv("BOT_TOKEN", "7980758371:AAHMbfhoXiTEVzOZjy5JjFRvToXtlukYG2s")
MONGO_URI = os.getenv("MONGO_URI", "")
LOG_CHANNEL = int(os.getenv("LOG_CHANNEL", 0))
