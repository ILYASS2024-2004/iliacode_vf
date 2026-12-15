# A implementer (Etudiants 6.1 & 6.2)
# Classifieur / Routeur IA d'intention (FR / EN / Darija) :
# Detecte automatiquement le type de demande (fonction, tests, explication, agent_outil)
# via embeddings (Qwen3-Embedding-0.6B) ou appel rapide LLM,
# afin d'appliquer automatiquement la bonne temperature depuis brique1_nlp/reglages.json
#
## Comment utiliser brique1_nlp/reglages.json ou brique2_serving/client_vllm.py ici :
##
## import json
## from shared.config import REGLAGES_PATH
## from brique2_serving.client_vllm import demander      # Option 1 : classification rapide via vLLM (T=0.0)
##
## def detecter_type(question: str) -> str:
##     # Retourne l'une des 4 cles de brique1_nlp/reglages.json :
##     # "fonction" | "tests" | "explication" | "agent_outil"
##     pass
##
## def charger_reglage(type_demande: str) -> dict:
##     reglages = json.loads(REGLAGES_PATH.read_text(encoding="utf-8"))
##     return reglages.get(type_demande, {"temperature": 0.2, "top_p": 0.95})
