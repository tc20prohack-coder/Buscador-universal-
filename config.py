import os

BOT_TOKEN = os.getenv("BOT_TOKEN", "").strip()
if not BOT_TOKEN:
    raise RuntimeError("Falta BOT_TOKEN. Configúralo en el entorno de Render o en .env local.")

ADMIN_IDS = {int(x) for x in os.getenv("ADMIN_IDS", "").replace(" ", "").split(",") if x.isdigit()}
WEB_RESULTS = max(1, min(int(os.getenv("WEB_RESULTS", "7")), 12))
INLINE_RESULTS = max(1, min(int(os.getenv("INLINE_RESULTS", "10")), 20))
PORT = int(os.getenv("PORT", "10000"))
