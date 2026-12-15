# A implementer (Etudiants 6.1 & 6.2)
# Point d'entree FastAPI (Python pur)
#
## Comment assembler les routes et verifier le pont Colab depuis ce fichier :
##
## from fastapi import FastAPI
## from fastapi.middleware.cors import CORSMiddleware
## from brique6_platform.backend import routes_chat, routes_repo, routes_metrics, routes_memory
## from shared.config import URL_COLAB_VLLM
##
## app = FastAPI(title="ILIACode API")
## app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])
##
## app.include_router(routes_chat.router)
## app.include_router(routes_repo.router)
## app.include_router(routes_metrics.router)
## app.include_router(routes_memory.router)
##
## @app.get("/api/health")
## def health():
##     return {"status": "ok", "colab_url": URL_COLAB_VLLM}
