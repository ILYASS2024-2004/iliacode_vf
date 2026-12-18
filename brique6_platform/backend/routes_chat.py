# A implementer (Etudiants 6.1 & 6.2)
# POST /api/chat/stream (streaming SSE + mise a jour asynchrone du resume memoire via BackgroundTasks)
#
## Comment utiliser orchestrateur.py et memory_manager.py ici :
##
## from fastapi import APIRouter, BackgroundTasks
## from pydantic import BaseModel
## from brique6_platform.backend.orchestrateur import traiter_demande
## from brique6_platform.backend.memory_manager import update_memory_async
## from brique6_platform.backend.rbac import verifier_role
##
## router = APIRouter(prefix="/api/chat", tags=["chat"])
##
## class ChatRequest(BaseModel):
##     user_id: str = "user_1"
##     role: str = "dev"                   # "dev" | "testeur" | "stagiaire" | "admin"
##     question: str
##     type_demande: str | None = None     # Si None -> detecte par router_intention.py
##
## @router.post("/stream")
## async def chat_stream(req: ChatRequest, background_tasks: BackgroundTasks):
##     verifier_role(req.role)
##     resultat = traiter_demande(req.user_id, req.role, req.question, req.type_demande)
##     # Lance le resume de l'historique EN ARRIERE-PLAN (0 ms d'attente pour l'utilisateur !)
##     if resultat["verdict_securite"] == "SAFE":
##         background_tasks.add_task(update_memory_async, req.user_id, req.role, req.question, resultat["reponse"])
##     # Retourner en streaming SSE (ou JSON simple selon besoin)
##     return resultat
