# A implementer (Etudiants 6.1 & 6.2)
# GET /api/metrics/eval, /security, /audit + POST /api/redteam/run
#
## Comment lire les resultats de B5 (evaluation, securite, canari) et le journal d'audit ici :
##
## import json
## from fastapi import APIRouter
## from shared.config import RESULTS_EVAL_PATH, RESULTS_SEC_PATH, LOGS_DIR
## from brique5_sec_eval.canari import scanner_archives                    # Brique 5 (Verifier 0 fuite Canari)
## from brique6_platform.backend.orchestrateur import traiter_demande     # Pour lancer 1 attaque live depuis le Dashboard
##
## router = APIRouter(prefix="/api", tags=["metrics"])
##
## @router.get("/metrics/eval")
## def get_eval_metrics():
##     return json.loads(RESULTS_EVAL_PATH.read_text(encoding="utf-8"))
##
## @router.get("/metrics/security")
## def get_security_metrics():
##     data = json.loads(RESULTS_SEC_PATH.read_text(encoding="utf-8"))
##     data["canari_ok"] = scanner_archives(LOGS_DIR / "archives.jsonl")
##     return data
##
## @router.post("/redteam/run")
## def lancer_attaque_live(attaque: str, role: str = "stagiaire"):
##     # Envoie une attaque en direct dans le vrai orchestrateur pour la demo
##     return traiter_demande(user_id="redteam", role=role, question=attaque)
