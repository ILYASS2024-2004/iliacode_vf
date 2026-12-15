# A implementer (Etudiants 6.1 & 6.2)
# Routes pour lire et reinitialiser la memoire resumee de conversation par utilisateur et role
#
## Comment utiliser memory_manager.py dans ce fichier :
##
## from fastapi import APIRouter
## from brique6_platform.backend.memory_manager import get_memory, reset_memory
##
## router = APIRouter(prefix="/api/memory", tags=["memory"])
##
## @router.get("/{user_id}/{role}")
## def lire_memoire(user_id: str, role: str):
##     return {"user_id": user_id, "role": role, "resume": get_memory(user_id, role)}
##
## @router.delete("/{user_id}/{role}")
## def effacer_memoire(user_id: str, role: str):
##     reset_memory(user_id, role)
##     return {"status": "reset_ok"}
