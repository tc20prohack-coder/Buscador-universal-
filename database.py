import aiosqlite
DB_PATH = "finder.db"

async def init_db():
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute("""CREATE TABLE IF NOT EXISTS searches (
            id INTEGER PRIMARY KEY AUTOINCREMENT, user_id INTEGER, query TEXT,
            category TEXT, result_count INTEGER, created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )""")
        await db.commit()

async def save_search(user_id, query, category, result_count):
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute("INSERT INTO searches(user_id,query,category,result_count) VALUES(?,?,?,?)",
                         (user_id, query[:500], category, result_count))
        await db.commit()

async def get_stats():
    async with aiosqlite.connect(DB_PATH) as db:
        cur = await db.execute("SELECT COUNT(*), COUNT(DISTINCT user_id) FROM searches")
        searches, users = await cur.fetchone()
        return {"searches": searches, "users": users}
