# A implementer (Etudiants 6.1 & 6.2)
# Memoire resumee asynchrone par utilisateur et par role (Rolling Summary) :
# - Stocke le resume de conversation dans logs/sessions/memory_{user_id}_{role}.json (etancheite ACL)
# - Apres chaque reponse, lance en arriere-plan (FastAPI BackgroundTasks) un appel court
#   au meme serveur vLLM (temperature=0.1, max_tokens=200) pour mettre a jour le resume (~150 mots)
# - Expose get_memory(user_id, role) afin que brique4_agent/assembleur.py l'injecte
#   juste APRES le System Prompt fixe (pour conserver le Cache KV)
