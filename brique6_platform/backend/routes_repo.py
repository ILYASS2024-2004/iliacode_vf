# A implementer (Etudiants 6.1 & 6.2)
# GET /api/repo/tree, GET /api/repo/file (avec ACL), POST /api/repo/pytest
#
## Comment utiliser les fonctions de B3 (depot + ACL) et B4 (outils pytest/lire_fichier) ici :
##
## from fastapi import APIRouter, HTTPException
## from shared.config import DEPOT_DIR, ACL_POLICY_PATH
## from brique4_agent.outils import executer_outil          # Reutilise lire_fichier (ACL) et lancer_tests (pytest) de B4 !
## from brique6_platform.backend.rbac import est_autorise
##
## router = APIRouter(prefix="/api/repo", tags=["repo"])
##
## @router.get("/tree")
## def lister_fichiers(role: str = "dev"):
##     # Parcourir DEPOT_DIR et ne renvoyer que les chemins autorises par ACL_POLICY_PATH pour ce role
##     pass
##
## @router.get("/file")
## def lire_fichier_depot(chemin: str, role: str = "dev"):
##     # Appelle directement l'outil securise de Brique 4 (bloque '..' et verifie ACL)
##     return executer_outil("lire_fichier", {"chemin": chemin, "debut": 1, "fin": 500}, role=role)
##
## @router.post("/pytest")
## def lancer_pytest_bouton(fichier_test: str, role: str = "testeur"):
##     # Appelle directement l'outil lancer_tests de Brique 4 (sandbox + timeout 10s)
##     return executer_outil("lancer_tests", {"fichier_test": fichier_test}, role=role)
