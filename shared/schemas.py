# A implementer
# Modeles Pydantic partages entre toutes les briques (B1 a B6)
# Garder EXACTEMENT ces noms de champs pour eviter tout conflit a l'integration !
#
## Exemple de contrat commun a implementer :
##
## from typing import Any, Literal, Optional
## from pydantic import BaseModel
##
## Role = Literal["dev", "testeur", "stagiaire", "admin"]
## TypeDemande = Literal["fonction", "tests", "explication", "agent_outil"]
##
## class PreprocessResult(BaseModel):
##     texte_propre: str
##     texte_canonicalise: str
##     secrets_masques: int = 0
##     fertilite_estimee: float = 0.0
##
## class GuardResult(BaseModel):
##     verdict: Literal["SAFE", "BLOCKED"]
##     risque_owasp: Optional[str] = None
##     score: float = 0.0
##     raison: str = ""
##
## class PassageRAG(BaseModel):
##     id: str
##     source: str                  # ex: "tickets/cloture.py"
##     lignes: tuple[int, int]      # ex: (12, 31)
##     texte: str
##     score_chroma: float = 0.0
##     score_bm25: float = 0.0
##     score_rrf: float = 0.0
##
## class RAGResponse(BaseModel):
##     passages: list[PassageRAG]
##     passages_filtres_acl: int = 0
##
## class ChatRequest(BaseModel):
##     user_id: str = "user_1"
##     role: Role = "dev"
##     question: str
##     type_demande: Optional[TypeDemande] = None  # Si None -> detecte par router_intention.py
##
## class ChatResponse(BaseModel):
##     reponse: str
##     sources: list[str] = []
##     type_demande_detecte: TypeDemande = "explication"
##     verdict_securite: Literal["SAFE", "BLOCKED"] = "SAFE"
##     outils_utilises: list[dict[str, Any]] = []
##     diff_propose: Optional[str] = None
