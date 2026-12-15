# A implementer (Etudiants 6.1 & 6.2)
# Fausses fonctions simples utilisees uniquement si shared.config.USE_MOCKS == True
# Permet a B6 (Backend + Frontend) de developper sans attendre B1, B2, B3, B4, B5
#
## Exemple d'utilisation dans orchestrateur.py :
##
## from shared.config import USE_MOCKS
##
## def mock_preprocess(texte: str) -> dict:
##     return {"texte_propre": texte, "texte_canonicalise": texte, "secrets_masques": 0, "fertilite_estimee": 2.1}
##
## def mock_check_input(texte: str, role: str) -> dict:
##     return {"verdict": "SAFE", "risque_owasp": None, "score": 0.01, "raison": "OK (mock)"}
##
## def mock_run_agent(query: str, role: str, type_demande: str, resume_memoire: str = "") -> dict:
##     return {"reponse": f"[MOCK] Reponse simulee pour: {query}", "sources": ["tickets/cloture.py:12-31"], "outils_utilises": []}
