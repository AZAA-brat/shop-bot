from aiogram import Bot, Dispatcher
from dotenv import load_dotenv
load_dotenv()
import os
from zoneinfo import ZoneInfo
import logging

CBU_URL = "https://cbu.uz/en/arkhiv-kursov-valyut/json/{currency}/{date}/"
SAMARKAND = ZoneInfo("Asia/Tashkent")
DB_PATH = "tracked.db"
bot_token = os.getenv("BOT_TOKEN")
logger = logging.getLogger(__name__)
bot = Bot(token=bot_token)
dp = Dispatcher()