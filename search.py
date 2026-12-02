import asyncio
from urllib.parse import quote_plus

async def _ddgs_search(query: str, category: str, limit: int = 8):
    from ddgs import DDGS
    mapping = {"web": "text", "image": "images", "video": "videos", "music": "videos", "all": "text"}
    kind = mapping.get(category, "text")
    def work():
        with DDGS() as ddgs:
            if kind == "text":
                raw = list(ddgs.text(query, max_results=limit))
                return [{"title": x.get("title",""), "url": x.get("href",""), "snippet": x.get("body",""), "source":"web"} for x in raw]
            if kind == "images":
                raw = list(ddgs.images(query, max_results=limit))
                return [{"title": x.get("title","Imagen"), "url": x.get("url",""), "snippet": x.get("image",""), "source":"images"} for x in raw]
            raw = list(ddgs.videos(query, max_results=limit))
            return [{"title": x.get("title","Vídeo"), "url": x.get("content","") or x.get("url",""), "snippet": x.get("description",""), "source":"video"} for x in raw]
    return await asyncio.to_thread(work)

async def universal_search(query: str, category: str = "all"):
    query = query.strip()
    if not query:
        return []
    try:
        results = await _ddgs_search(query, category)
    except Exception:
        results = []
    # For music, provide a dependable search fallback without pretending to host/download media.
    if category == "music" and not results:
        results = [{"title": "Buscar música en YouTube", "url": "https://www.youtube.com/results?search_query="+quote_plus(query), "snippet": "Resultados de búsqueda de YouTube.", "source":"fallback"}]
    if category == "all" and not results:
        results = [{"title": "Buscar en Google", "url": "https://www.google.com/search?q="+quote_plus(query), "snippet": "Búsqueda web alternativa.", "source":"fallback"}]
    return results
