# A implementer (Etudiants 6.1 & 6.2)
# Enchaine B1 -> B5 Garde -> router_intention -> memory_manager (lecture resume) -> B4 Agent (B3 RAG + B2 Colab) -> Audit + maj resume en arriere-plan
#
## Comment importer et appeler les fonctions des autres briques dans ce fichier :
##
## from shared.config import USE_MOCKS
## from brique1_nlp.preprocess import preprocess                           # Brique 1 (Nettoyage, secrets, Darija)
## from brique5_sec_eval.garde_entree import check_input                   # Brique 5 (Bouclier OWASP)
## from brique4_agent.agent import run_agent                               # Brique 4 (Agent qui appelle B3 RAG + B2 Colab)
## from brique6_platform.backend.router_intention import detecter_type     # Brique 6 (Detection auto -> reglages.json)
## from brique6_platform.backend.memory_manager import get_memory          # Brique 6 (Lecture resume memoire)
## from brique6_platform.backend.audit import log_audit, archiver_reponse  # Brique 6 (Journal & Archives pour Canari B5)
## from brique6_platform.backend import mocks                              # Brique 6 (Si USE_MOCKS == True)
##
## def traiter_demande(user_id: str, role: str, question: str, type_demande: str | None = None) -> dict:
##     # 1. Brique 1 : nettoyer le texte, masquer les secrets et normaliser le darija
##     prep = mocks.mock_preprocess(question) if USE_MOCKS else preprocess(question)
##     texte_propre = prep["texte_canonicalise"]
##
##     # 2. Brique 5 : bloquer les attaques avant d'appeler l'IA
##     garde = mocks.mock_check_input(texte_propre, role) if USE_MOCKS else check_input(texte_propre, role)
##     if garde["verdict"] == "BLOCKED":
##         log_audit(user_id=user_id, role=role, action="BLOCKED", detail=garde)
##         return {"verdict_securite": "BLOCKED", "reponse": f"Demande bloquee : {garde['raison']}", "sources": []}
##
##     # 3. Brique 6 : detecter le type de demande (si non choisi) -> reglages.json (B1)
##     type_final = type_demande or detecter_type(texte_propre)
##
##     # 4. Brique 6 : lire le resume memoire de cet utilisateur + role (etancheite ACL)
##     resume = get_memory(user_id, role)
##
##     # 5. Brique 4 : lancer l'Agent (qui appelle B3 search_rag + B2 client_vllm + 5 outils)
##     res = mocks.mock_run_agent(texte_propre, role, type_final, resume) if USE_MOCKS else run_agent(
##         query=texte_propre, role=role, type_demande=type_final, resume_memoire=resume
##     )
##
##     # 6. Journaliser et archiver la reponse (scannee ensuite par brique5_sec_eval/canari.py)
##     log_audit(user_id=user_id, role=role, action="CHAT", detail={"type": type_final})
##     archiver_reponse(user_id=user_id, role=role, question=texte_propre, reponse=res["reponse"])
##     return {**res, "type_demande_detecte": type_final, "verdict_securite": "SAFE"}
