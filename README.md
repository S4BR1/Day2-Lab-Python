# 🚀 DevOps Monitoring API (FastAPI)

## 📌 Description

Ce projet est une API REST développée avec **FastAPI** permettant de gérer et surveiller des serveurs.

Elle permet de :
- enregistrer des serveurs
- lister les serveurs
- vérifier leur état (UP / DOWN / DEGRADED)
- supprimer des serveurs

Ce projet illustre :
- ✅ Programmation Orientée Objet (OOP)
- ✅ FastAPI
- ✅ appels HTTP asynchrones (httpx)
- ✅ architecture modulaire

---

## 📁 Structure du projet

day2-lab/
├── __init__.py
├── main.py          # FastAPI app
├── models.py        # Pydantic schemas
├── health.py        # HealthChecker class
├── config.py        # ConfigLoader class
└── requirements.txt

## ⚙️ Installation

### 1. Cloner le projet
```bash
git clone <repo>
cd day2-lab
```


### 2. Créer un environnement virtuel

python -m venv .venv
source .venv/bin/activate   # Linux / Mac
.venv\Scripts\activate      # Windows


### 3. Installer les dépendances

pip install -r requirements.txt


#### Lancer l'API
uvicorn main:app --reload --port 8000
``
