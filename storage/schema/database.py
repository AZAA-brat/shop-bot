from storage.schema.connection import get_connection

async def init_db():
    async with get_connection() as conn:
        await conn.executescript(
            """
            CREATE TABLE IF NOT EXISTS users(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                telegram_id INTEGER NOT NULL UNIQUE,
                username TEXT,
                language TEXT NOT NULL DEFAULT 'en' CHECK (language IN ('ru', 'en')),
                created_at TEXT NOT NULL DEFAULT (datetime('now'))
            );
            CREATE TABLE IF NOT EXISTS companies(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                company TEXT NOT NULL COLLATE NOCASE,
                created_at TEXT NOT NULL DEFAULT (datetime('now')),
                UNIQUE(user_id, company),
                FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
            );
            CREATE TABLE IF NOT EXISTS contracts(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                company_id INTEGER NOT NULL,
                amount INTEGER NOT NULL CHECK (amount > 0),
                usd_amount INTEGER NOT NULL CHECK (usd_amount > 0),
                rate INTEGER NOT NULL CHECK (rate > 0),
                contract TEXT NOT NULL,
                created_at TEXT NOT NULL DEFAULT (datetime('now')),
                FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
                FOREIGN KEY (company_id) REFERENCES companies(id) ON DELETE CASCADE
            );
            CREATE INDEX IF NOT EXISTS idx_contracts_user_created_at
                ON contracts(user_id, created_at);
            CREATE INDEX IF NOT EXISTS idx_contracts_company_id
                ON contracts(company_id);
            """
        )