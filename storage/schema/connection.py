import aiosqlite
from contextlib import asynccontextmanager
from utils.config import DB_PATH

@asynccontextmanager
async def get_connection():
    async with aiosqlite.connect(DB_PATH) as conn:
        await conn.execute("PRAGMA foreign_key = ON")
        conn.row_factory = aiosqlite.Row
        yield conn
