"""Entrypoint serverless Vercel (runtime Python / ASGI).

FreeSearch est un métamoteur sans état : chaque requête /search interroge les
moteurs (DuckDuckGo, Brave, Bing, Yahoo, Wikipédia…) en direct. Aucun travail
de fond n'est nécessaire — il suffit d'exposer l'app FastAPI.
"""

from freesearch.api import app  # FastAPI app (create_app())

__all__ = ["app"]
