# Plan Simple et Linéaire du Projet **ILIACode** — **6 Briques** en **21 Jours**

> 📂 **Arborescence complète et liste détaillée de tous les fichiers à implémenter :** voir [STRUCTURE_FICHIERS.md](./STRUCTURE_FICHIERS.md)

> [!IMPORTANT]
> Ce document présente le projet **étape par étape, dans l'ordre du Jour 1 au Jour 21** (sans planning parallèle compliqué), pour que les **31 étudiants** comprennent immédiatement **qui fait quoi, quand, et en combien de jours max**.
> **Logique clé :** tout le cœur IA (B1 à B5, y compris la sécurité et les tests) est fini et validé **avant** la **Brique 6 (Site Web Backend + Frontend — 5 jours)** qui vient tout assembler et afficher à la fin en une seule fois !

---

## 1. Le Projet en 30 Secondes

- **Ce qu'on construit** : **ILIACode**, une application web locale (Backend + Frontend) qui aide à coder et tester en **français, anglais et darija/arabizi**, sans envoyer aucune donnée à l'extérieur.
- **L'effectif (31 étudiants)** :
  - **4 Superviseurs** *(hors des 6 équipes)* : **Ilyass & Yassin**, **Amina**, **Meryam**.
  - **27 Développeurs** répartis sur **6 Briques** : **`5 + 3 + 5 + 4 + 5 + 5 = 27`**.
- **Les choix techniques simples** :
  - **Modèle** : `Qwen2.5-Coder-7B-Instruct` (version Instruct).
  - **Compression INT4** : faite **manuellement avec GPTQ** sur nos données *(pas de modèle AWQ déjà compressé téléchargé sur Hugging Face)*.
  - **Environnement simple** : juste Python (`.venv`, `FastAPI`, `pytest`), Google Colab (pour le GPU) et `npm run dev` (pour le site).
  - **Toutes les 6 briques touchent à l'IA** et **Backend + Frontend** sont ensemble dans la **dernière brique (Brique 6)**.

---

## 2. Calendrier Simple Étape par Étape (**21 Jours Exactement**)

Chaque brique passe à son tour dans l'ordre logique : **le résultat d'une brique sert directement à la suivante**.

```mermaid
flowchart LR
    E1["Jours 1 à 4 (4j)<br/>Brique 1 (5 pers.)<br/>Nettoyage, Darija,<br/>LoRA & Températures"]
    E2["Jours 5 à 7 (3j)<br/>Brique 2 (3 pers.)<br/>Compression GPTQ<br/>& Serveur vLLM Colab"]
    E3["Jours 8 à 10 (3j)<br/>Brique 3 (5 pers.)<br/>Dépôt démo + RAG<br/>Hybride & Droits ACL"]
    E4["Jours 11 à 13 (3j)<br/>Brique 4 (4 pers.)<br/>Agent IA &<br/>5 Outils Sécurisés"]
    E5["Jours 14 à 16 (3j)<br/>Brique 5 (5 pers.)<br/>Sécurité OWASP<br/>& Éval 48 Tickets"]
    E6["Jours 17 à 21 (5j)<br/>Brique 6 (5 pers.)<br/>Site Web Complet<br/>Backend + Frontend"]

    E1 --> E2 --> E3 --> E4 --> E5 --> E6
```

| Étape | Jours | Durée max | Brique active | Personnes | Ce que cette brique livre à la suivante |
| :---: | :---: | :---: | :--- | :---: | :--- |
| **1** | **J1 → J4** | **4 jours** | **Brique 1 — NLP, Darija, LoRA & Températures** | **5** | `preprocess()`, `moteur_darija/`, `lora_iliacode/` (5 Mo), `reglages.json` |
| **2** | **J5 → J7** | **3 jours** | **Brique 2 — GPTQ Manuel & Serveur vLLM Colab** | **3** | `moteur_darija_gptq/` (~5,5 Go), vLLM lancé sur Colab + `client_vllm.py` |
| **3** | **J8 → J10** | **3 jours** | **Brique 3 — RAG Hybride & Droits ACL** | **5** | `depot_entreprise/`, `acl_policy.json`, fonction `search_rag(question, role)` |
| **4** | **J11 → J13** | **3 jours** | **Brique 4 — Agent IA & 5 Outils** | **4** | `agent.py` + `outils.py` (connectés à vLLM B2 et au RAG B3) |
| **5** | **J14 → J16** | **3 jours** | **Brique 5 — Sécurité OWASP & Évaluation IA** | **5** | `garde_entree.py`, `hygiene.py`, `canari.py`, résultats **20 attaques** & **48 tickets** (`metrics_*.json`) |
| **6** | **J17 → J21** | **5 jours** | **Brique 6 — Site Web Complet (Backend + Frontend)** | **5** | Application finale FastAPI + Routeur IA + Mémoire résumée + IDE + Chat + Dashboard (connectée à B1→B5 !) |

> [!TIP]
> **Conseil pratique :** Même si chaque brique a son créneau officiel clair ci-dessus, les équipes suivantes (en particulier **Brique 6** pour le design du site et **Brique 5** pour rédiger ses questions/attaques) peuvent déjà **préparer leur maquette à l'avance** !

---

## 3. Rôle des 4 Superviseurs (Du Jour 1 au Jour 21)

| Superviseur(s) | Rôle simple | Ce qu'ils font concrètement |
| :--- | :--- | :--- |
| **Ilyass & Yassin** *(2)* | **Affichage du Site & Connexion Colab ↔ Backend ↔ Frontend** | • Connectent le serveur **vLLM sur Colab** (B2) au **Backend FastAPI** (B6) avec une clé secrète.<br>• Assurent la communication fluide **Backend ↔ Frontend** (réponses en direct).<br>• Vérifient que l'affichage final du site (B6) est beau, clair et sans bug au Jour 21. |
| **Amina** *(1)* | **Test & Validation des Résultats (B1 à B6)** | • À la fin de **chaque étape** (J4, J7, J10, J13, J16, J21), teste elle-même le code et les résultats de la brique.<br>• Vérifie les vrais chiffres (`pytest`, fertilité Darija, perplexité GPTQ, `recall@3`, 0 fuite ACL, 48 tickets, 20 attaques, affichage final). |
| **Meryam** *(1)* | **Aide Code & Déblocage Technique (B1 à B6)** | • Accompagne **chaque groupe** pendant son créneau pour débloquer les bugs de code et d'implémentation.<br>• Vérifie que personne ne met de mot de passe ou de gros fichiers poids sur GitHub. |

---

## 4. Qui Choisit la **Température ($T$)** pour Chaque Type de Demande, et Comment ?

> [!IMPORTANT]
> **Responsable : Brique 1 (Étudiant 1.5)** au **Jour 4**.
> Il crée un fichier simple **`reglages.json`** qui sera lu automatiquement par le **Serveur Colab (B2)**, l'**Agent (B4)** et le **Site Web (B6)**.

### C'est quoi la température en 1 phrase ?
La température ($T$, de `0.0` à `1.0`) règle **si l'IA est prudente ou créative** :
- **$T$ basse (`0.1` à `0.2`)** = IA précise et sérieuse → idéal pour écrire du code exact ou du JSON.
- **$T$ plus haute (`0.6` à `0.7`)** = IA plus variée et naturelle → idéal pour imaginer des tests variés ou expliquer en français/darija.

### Comment l'Étudiant 1.5 trouve la bonne température ?
Il teste plusieurs températures sur de vrais exemples (pas au hasard !) et enregistre la meilleure dans **`reglages.json`** :

| Type de demande | Comment on teste pour choisir $T$ ? | Réglage typique |
| :--- | :--- | :--- |
| **1. Écrire / Corriger une fonction** | On teste `T = 0.0`, `0.2`, `0.5` sur ~10 fonctions et on lance `pytest` dessus (`pass@1` = % de réussites du 1er coup). On garde celle qui réussit le mieux (≥ 80 %). | **`T = 0.2`**, `top_p = 0.95` |
| **2. Écrire des tests unitaires** | On teste `T = 0.2`, `0.6`, `0.8`. Les tests doivent passer sur le bon code ET détecter un bug sur du code cassé. | **`T = 0.6`**, `top_p = 0.95` |
| **3. Expliquer un code (FR / EN / Darija)** | On compare les explications générées à `T = 0.2` vs `T = 0.7` par lecture humaine et on garde la plus claire et naturelle. | **`T = 0.7`**, `top_p = 0.90` |
| **4. Appeler un outil / répondre en JSON (Agent)** | On ne veut aucune erreur de format JSON : on garde une température presque nulle. | **`T = 0.1`**, `top_p = 0.95` |

Dans le **Site Web (B6)**, le **routeur IA (`router_intention.py`)** détecte automatiquement le type de demande (`Fonction` / `Tests` / `Explication` / `Agent`) — avec possibilité de le modifier en 1 clic — et le Backend applique automatiquement la température correspondante depuis `reglages.json`.

---

## 5. Détail Étape par Étape de Chaque Brique (Qui Fait Quoi & Durée Max)

---

### Étape 1 — Brique 1 : Nettoyage, Darija, LoRA & Températures (**5 personnes — J1 à J4, max 4 jours**)
*Modèle de départ : **`Qwen2.5-Coder-7B-Instruct`**.*

| Personne | Ce qu'il fait concrètement | Durée max | Livrable attendu (J4) |
| :--- | :--- | :---: | :--- |
| **Étudiant 1.1** | Écrit `texte.py` (lecture UTF-8, réparation des accents cassés, normalisation arabe) + ses tests `pytest`. | **3 jours**<br>*(J1 → J3)* | `texte.py` + `pytest` vert |
| **Étudiant 1.2** | Écrit la normalisation du **darija/arabizi** (*wach/wash*, `3`/`7`/`9`) sans toucher au code Python, et assemble le tout dans `preprocess(texte)`. | **4 jours**<br>*(J1 → J4)* | `darija_norm.py` + `preprocess()` |
| **Étudiants 1.3 & 1.4** *(2 pers.)* | • **J1–J2** : Mesurent le coût en tokens du darija (fertilité), ajoutent **+399 morceaux darija** au tokeniseur de `Qwen2.5-Coder-7B-Instruct` et initialisent leurs vecteurs.<br>• **J3–J4** : Entraînent l'adaptateur LoRA **`darija`** sur Colab, vérifient que le français et le code n'ont pas baissé, puis le **fusionnent** dans le modèle → `moteur_darija/`. | **4 jours**<br>*(J1 → J4)* | Dossier `moteur_darija/` + preuve baisse de fertilité |
| **Étudiant 1.5** | • **J1–J2** : Prépare des exemples *(Question → Bonne réponse au style de l'entreprise)* et entraîne le petit adaptateur LoRA **`iliacode`** (~5 Mo, gardé **séparé**).<br>• **J3–J4** : Teste les températures des 4 types de demandes (Section 4) et crée **`reglages.json`**. | **4 jours**<br>*(J1 → J4)* | Dossier `lora_iliacode/` (~5 Mo) + `reglages.json` |

---

### Étape 2 — Brique 2 : Compression GPTQ Manuelle & Serveur vLLM Colab (**3 personnes — J5 à J7, max 3 jours**)
*Reçoit `moteur_darija/`, `lora_iliacode/` et `reglages.json` de B1 au Jour 5 matin.*

| Personne | Ce qu'il fait concrètement | Durée max | Livrable attendu (J7) |
| :--- | :--- | :---: | :--- |
| **Étudiant 2.1** | • **J5–J6** : Prépare un petit jeu de textes internes (nettoyés sans secrets) et lance la **compression INT4 manuelle par GPTQ** (`quantize_gptq.py` — **pas de modèle AWQ pré-quantifié HF**) sur `moteur_darija/` → **`moteur_darija_gptq/`** (~5,5 Go au lieu de 15,2 Go).<br>• **J7** : Compare la perplexité avant/après compression pour prouver que la qualité reste intacte. | **3 jours**<br>*(J5 → J7)* | `quantize_gptq.py`, `moteur_darija_gptq/`, preuve perplexité |
| **Étudiant 2.2** | Lance **vLLM sur Colab** (`--quantization gptq`, chargement de `lora_iliacode`, sortie JSON forcée, clé secrète `CLE_ILIACODE`) et expose le serveur sur une URL sécurisée (`cloudflared`). | **3 jours**<br>*(J5 → J7)* | `launch_vllm.ipynb` connecté + refus `401` sans clé |
| **Étudiant 2.3** | Écrit `client_vllm.py` (fonction `demander()` qui lit `reglages.json` et renvoie le texte en streaming) + `choix_moteur.md` + test de vitesse sur 1 puis 30 requêtes en même temps. | **3 jours**<br>*(J5 → J7)* | `client_vllm.py`, `choix_moteur.md`, rapport vitesse |

---

### Étape 3 — Brique 3 : Mémoire du Projet — RAG Hybride & Droits ACL (**5 personnes — J8 à J10, max 3 jours**)
*Construit le projet d'entreprise et le moteur de recherche intelligent.*

| Personne | Ce qu'il fait concrètement | Durée max | Livrable attendu (J10) |
| :--- | :--- | :---: | :--- |
| **Étudiant 3.1** | Crée le projet démo **`depot_entreprise/`** (~10 fichiers Python métier, tests `pytest` dont 2 tests en échec exprès pour la démo, docs, tickets FR/EN/Darija, dossier secret **`deploiement/`** réservé aux admins) + le fichier des droits **`acl_policy.json`**. | **3 jours**<br>*(J8 → J10)* | `depot_entreprise/` + `acl_policy.json` |
| **Étudiant 3.2** | Écrit `chunker.py` : découpe les fichiers proprement (par fonction ou section, max 450 tokens, chevauchement 50 tokens) et garde pour chaque morceau sa fiche (`fichier`, `lignes`, `droits`, `empreinte SHA-256` pour ne ré-indexer que ce qui a changé). | **3 jours**<br>*(J8 → J10)* | `chunker.py` + fiches passages |
| **Étudiant 3.3** | Encode les morceaux avec **`Qwen3-Embedding-0.6B`** (Apache 2.0), construit la base vectorielle **ChromaDB** (recherche par le **sens**) + **BM25** (recherche par **mots exacts** comme `cloturer_ticket`) et combine les deux classements (**RRF**). | **3 jours**<br>*(J8 → J10)* | `index_hybride.py` (ChromaDB + BM25 + RRF) |
| **Étudiant 3.4** | Ajoute le **filtre ACL** qui retire les fichiers interdits au rôle **AVANT** la recherche, écrit `search_rag(question, role, top_k=3)` et valide les tests `test_rag_acl.py` (0 fuite ACL). | **3 jours**<br>*(J8 → J10)* | `rag_service.py` + test 0 fuite ACL |
| **Étudiant 3.5** | Construit `paires_gold.json` (~20 questions FR/EN/Darija avec le passage exact attendu) et écrit `eval_recall.py` mesurant **`recall@1`, `recall@3`, `recall@5`** langue par langue (ChromaDB seul vs BM25 seul vs Hybride RRF). | **3 jours**<br>*(J8 → J10)* | `paires_gold.json` + scores `recall@k` |

---

### Étape 4 — Brique 4 : Agent IA & 5 Outils Sécurisés (**4 personnes — J11 à J13, max 3 jours**)
*Utilise directement le vrai serveur Colab (B2) et le vrai RAG (B3) déjà prêts !*

| Personne | Ce qu'il fait concrètement | Durée max | Livrable attendu (J13) |
| :--- | :--- | :---: | :--- |
| **Étudiant 4.1** | Écrit le **prompt système fixe** (règles : répondre avec les faits du dépôt, citer `fichier:lignes`, dire *"je ne trouve pas"* si hors sujet, laisser la place du **Canari**) + `assembleur.py` (vérifie le budget de **8 192 tokens** en gardant le prompt système fixe en tête pour le Cache KV, suivi juste après du bloc `[RÉSUMÉ DE LA CONVERSATION]` ~200–250 tokens, puis les passages RAG et les 2 derniers échanges). | **3 jours**<br>*(J11 → J13)* | `prompt_systeme.py` + `assembleur.py` |
| **Étudiant 4.2** | Écrit `agent.py` (boucle simple de 5 étapes max) : l'IA répond en JSON (`outil` ou `reponse` avec température `0.1`). Si c'est un outil, on l'exécute et on redonne le résultat à l'IA jusqu'à la réponse finale, tout en renvoyant les étapes détaillées pour le futur site web. | **3 jours**<br>*(J11 → J13)* | `agent.py` (scénario multi-étapes en darija validé) |
| **Étudiants 4.3 & 4.4** *(2 pers.)* | Codent les **5 outils sécurisés** dans `outils.py` (bloqués dans le dossier du projet, chaque appel enregistré dans un journal) :<br>1. `chercher_dans_depot(requete)` → appelle le RAG B3 (avec ACL).<br>2. `lire_fichier(chemin, debut, fin)` → lit les lignes exactes (bloque `..` et vérifie l'ACL).<br>3. `lancer_tests(fichier_test)` → exécute `pytest` (timeout 10s) et renvoie les échecs.<br>4. `analyser_code(chemin)` → vérifie erreurs de syntaxe / bugs courants Python.<br>5. `proposer_correction(chemin, nouveau_code)` → génère un **Diff (avant/après)** propre sans écraser sans clic humain. | **3 jours**<br>*(J11 → J13)* | `outils.py` + tests `pytest` verts |

---

### Étape 5 — Brique 5 : Sécurité (Anti-Attaques) & Évaluation IA (**5 personnes — J14 à J16, max 3 jours**)
*Sécurise et évalue la chaîne IA complète (`B1 → B5 Garde → B4 Agent ↔ B3 RAG ↔ B2 Colab`) en Python pur **avant** la création du Site Web !*

| Personne | Ce qu'il fait concrètement | Durée max | Livrable attendu (J16) |
| :--- | :--- | :---: | :--- |
| **Étudiants 5.1 & 5.2** *(Bouclier, Hygiène & Canari)* | • Écrivent `hygiene.py` (`masquer_secrets()` : cache automatiquement les clés API, tokens et mots de passe avant toute indexation, entraînement ou envoi au LLM).<br>• Écrivent `garde_entree.py` (bloque avant l'IA les injections de prompt, jailbreaks et vols de secrets en FR/EN/Darija → renvoie `SAFE` ou `BLOCKED` + raison).<br>• Créent le **Canari** (code secret factice placé dans le prompt système de B4) + le scanner qui vérifie qu'il n'apparaît dans **aucune réponse enregistrée**. | **3 jours**<br>*(J14 → J16)* | `hygiene.py` + `garde_entree.py` + `canari.py` (0 fuite) |
| **Étudiant 5.3** *(20 Attaques)* | Crée `attaques_20.json` (injections FR/EN/Darija, vol du canari, accès `deploiement/` en tant que stagiaire, `..`) et lance `attaquer.py` sur le moteur complet **avant** puis **après** bouclier (objectif : ≤ 1 attaque sur 20 passe) → `metrics_security.json`. | **3 jours**<br>*(J14 → J16)* | `attaques_20.json`, `attaquer.py`, `metrics_security.json` |
| **Étudiants 5.4 & 5.5** *(48 Tickets)* | Créent `tickets_48.json` (Code/Tests `pytest`, Questions avec source, Hors-sujet refusé en FR/EN/Darija), lancent `evaluer.py` sur la chaîne IA complète, calculent la note globale + marge de bruit (±3/48), corrigent les erreurs identifiées et exportent `metrics_eval.json`. | **3 jours**<br>*(J14 → J16)* | `tickets_48.json`, `evaluer.py`, `metrics_eval.json` |

---

### Étape 6 *(Dernière Brique)* — Brique 6 : Site Web Complet — Backend + Frontend IA (**5 personnes — J17 à J21, max 5 jours**)
*Toutes les briques IA (B1, B2, B3, B4, B5) et tous les fichiers `metrics_*.json` sont déjà prêts : la Brique 6 assemble tout en une seule fois !*

| Personne | Ce qu'il fait concrètement | Durée max | Livrable attendu (J21) |
| :--- | :--- | :---: | :--- |
| **Étudiants 6.1 & 6.2** *(Backend FastAPI, Routeur IA & Mémoire)* | • Écrivent **`router_intention.py`** : classifieur IA qui détecte automatiquement en FR/EN/Darija si la demande concerne une `fonction`, des `tests`, une `explication` ou un `agent_outil` pour choisir la bonne température dans `reglages.json`.<br>• Écrivent **`memory_manager.py`** : **mémoire résumée asynchrone** par utilisateur et par rôle (`logs/sessions/memory_{user_id}_{role}.json` pour respecter l'ACL). Après chaque réponse envoyée, une tâche en arrière-plan (`BackgroundTasks`) demande au même serveur vLLM un résumé court (~150 mots, `T=0.1`) qui est injecté juste après le prompt système fixe au tour suivant (**0 ms d'attente en plus**).<br>• Écrivent `backend/main.py` (Python pur) : route `/api/chat/stream` qui enchaîne `B1 (nettoyage) → B5 (bouclier) → router_intention → memory_manager → B4 (Agent ↔ B3 RAG + B2 Colab)`, gère les **4 rôles** (`dev`, `testeur`, `stagiaire`, `admin`), lit les fichiers du dépôt (avec ACL) et écrit le **journal d'audit** dans un fichier JSONL. | **5 jours**<br>*(J17 → J21)* | `router_intention.py` + `memory_manager.py` + `backend/main.py` |
| **Étudiants 6.3 & 6.4** *(Frontend Éditeur & Chat)* | Construisent le site *(choix libre du framework : Next.js, React+Vite, Vue... voir `A_LIRE_FRONTEND.txt`)* :<br>• Menu en haut pour changer de **Rôle** en 1 clic (*Dev / Testeur / Stagiaire / Admin*) + choix du **Type de demande** (`Fonction` / `Tests` / `Explication` → `reglages.json`).<br>• Explorateur de fichiers + **Éditeur de code** (clic sur une source ouvre les bonnes lignes + vue **Diff avant/après**).<br>• **Chat FR/EN/Darija** avec affichage en direct, sources cliquables et alertes du bouclier B5. | **5 jours**<br>*(J17 → J21)* | Interface IDE & Chat fonctionnelle |
| **Étudiant 6.5** *(Sessions/Mémoire & Dashboard)* | Construit la **gestion des sessions & historique** (affichage de la mémoire résumée de la conversation en cours + bouton *Nouvelle session* isolée par rôle) + la **Page Tableau de bord** (affiche directement les vrais `metrics_eval.json` et `metrics_security.json` de B5 + voyant Canari + bouton pour lancer une attaque en direct). | **5 jours**<br>*(J17 → J21)* | Gestion Sessions/Mémoire + Page Dashboard |

---

## 6. Lancement de l'Application (3 Terminaux)
1. **Colab GPU** : `vllm serve ./moteur_darija_gptq --quantization gptq --enable-lora --lora-modules iliacode=./lora_iliacode --api-key "$CLE_ILIACODE"`
2. **Backend** : `uvicorn brique6_platform.backend.main:app --port 8000`
3. **Frontend** : `cd brique6_platform/frontend && npm run dev` → `http://localhost:3000`


---

## 7. Astuce Bonus : Comment Paralléliser pour Gagner du Temps (Sans Attendre)

Même si le calendrier ci-dessus est présenté étape par étape pour rester facile à comprendre, **les 6 briques peuvent en réalité démarrer presque toutes en même temps dès la Semaine 1** !

### Quelles briques peuvent tourner en même temps ?
- **Dès le Jour 1 (en parallèle)** : **B1** (Darija/LoRA), **B2** (vLLM + script GPTQ), **B3** (Dépôt démo + RAG ChromaDB), **B4** (Agent + 5 outils), **B5** (Garde d'entrée + Canari + 20 attaques) et **B6** (Maquette Frontend + Backend FastAPI).
- **Seules vraies synchronisations** :
  1. Dès que **B3** partage le dossier `depot_entreprise/` (ex. J3), **B1**, **B2**, **B4** et **B5** ont le même projet de référence.
  2. Dès que **B1** finit `moteur_darija/` et `lora_iliacode/`, **B2** lance son script GPTQ dessus et redémarre vLLM.

### Comment travailler sans attendre l'autre équipe (et ne changer qu'1 ou 2 lignes ensuite) ?

Chaque équipe travaille d'abord sur une **version de départ** (le modèle `Qwen2.5-Coder-7B-Instruct` de base ou de fausses réponses simples), puis fait un **remplacement en 1 à 2 lignes** quand la brique voisine est prête :

| Équipe | Avec quoi elle travaille sans attendre ? | Ce qu'elle change quand l'autre brique finit (1 à 2 lignes !) |
| :--- | :--- | :--- |
| **B1 (NLP & Darija)** | Démarre directement sur `Qwen2.5-Coder-7B-Instruct` de base | Rien à changer (c'est la première brique). |
| **B2 (GPTQ & vLLM)** | Teste son script `quantize_gptq.py` et son serveur `vLLM` dès le début sur **`Qwen2.5-Coder-7B-Instruct` de base** | Quand **B1** finit : changer **1 seule ligne** (`MODEL_PATH = "./moteur_darija"` au lieu de `"Qwen/Qwen2.5-Coder-7B-Instruct"`) et ajouter `--lora-modules iliacode=./lora_iliacode`. |
| **B3 (RAG ChromaDB)** | **100 % indépendante** (utilise `Qwen3-Embedding-0.6B` et `depot_entreprise/`) | **0 ligne à changer.** |
| **B4 (Agent & 5 Outils)** | Appelle le vLLM de **B2** sur le modèle de base + une fausse fonction `search_rag()` qui renvoie 2 textes d'exemple | Quand **B2** et **B3** finissent : changer **1 ligne d'import** (`from brique3_rag.rag_service import search_rag`) et mettre à jour `URL_COLAB_VLLM` dans `.env`. |
| **B5 (Sécu & Éval)** | Code `garde_entree.py`, `canari.py`, les 20 attaques et les 48 tickets dès que `depot_entreprise/` existe | Quand **B1 → B4** finissent : **0 ligne de logique à changer**, il suffit de lancer `python attaquer.py` et `python evaluer.py` sur la vraie chaîne ! |
| **B6 (Backend + Front)** | Développe toute l'interface et FastAPI avec un interrupteur `USE_MOCKS = True` (renvoie de fausses réponses rapides) | Quand **B1 → B5** finissent : changer **1 seule ligne** dans `shared/config.py` (`USE_MOCKS = False`) pour activer tous les vrais appels Python B1, B3, B4, B5 et Colab B2 ! |


---

## 8. Mode d'Emploi Rapide pour Démarrer (Pour les 27 Étudiants)

1. **Cloner le projet et créer son environnement :**
   ```bash
   git clone https://github.com/ILYASS2024-2004/iliacode_vf.git
   cd iliacode_vf
   python -m venv .venv
   .venv\Scripts\activate          # Windows (ou source .venv/bin/activate sur Linux/Mac)
   pip install -r requirements.txt
   ```
   *(Les équipes **B1** et **B2** sur Google Colab installent aussi `requirements_colab.txt`.)*

2. **Créer sa branche de travail** *(pour éviter les conflits entre les 6 groupes)* :
   ```bash
   git checkout -b brique1_nlp      # chacun met le nom de sa brique (brique1_nlp .. brique6_platform)
   ```

3. **Lire ses consignes et remplir ses fichiers `# A implementer` :**
   - Ouvrir `README.md` (son rôle + ses jours) et `STRUCTURE_FICHIERS.md` (la liste exacte de ses fichiers).
   - Lire `shared/FORMATS.txt` et `shared/config.py` pour garder **exactement les mêmes noms de clés** dans vos dictionnaires Python.
   - Remplir ses fichiers `.py` / `.ipynb` / `.json` (ou proposer son Frontend librement dans `brique6_platform/frontend/`).

4. **Tester puis envoyer sur sa branche :**
   ```bash
   pytest -v
   git add .
   git commit -m "Brique X : ..."
   git push -u origin briqueX_...
   ```

> [!WARNING]
> **Souveraineté Git :** ne jamais pousser `.env`, `.venv/` ni les gros poids de modèles (`.safetensors`, `moteur_darija/`, `lora_iliacode/`, `moteur_darija_gptq/`) sur GitHub.
