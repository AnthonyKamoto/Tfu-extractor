"""
jira_client.py
--------------
Connexion à l'API Jira depuis les variables du fichier config/.env
"""

import os
from pathlib import Path
from dotenv import load_dotenv
from jira import JIRA

# Charge les variables d'environnement depuis config/.env
load_dotenv(Path(__file__).parent.parent / "config" / ".env")


def get_jira_client() -> JIRA:
    """Retourne un client Jira authentifié (credentials depuis config/.env)."""
    url   = os.getenv("JIRA_URL")
    email = os.getenv("JIRA_EMAIL")
    token = os.getenv("JIRA_API_TOKEN")

    manquants = [nom for nom, val in [("JIRA_URL", url), ("JIRA_EMAIL", email), ("JIRA_API_TOKEN", token)] if not val]
    if manquants:
        raise EnvironmentError(
            f"Variables manquantes dans config/.env : {', '.join(manquants)}\n"
            "Copiez config/.env.example en config/.env et remplissez vos valeurs."
        )

    client = JIRA(server=url, basic_auth=(email, token))
    print(f"Connexion Jira réussie : {url}")
    return client


def get_project_key() -> str:
    """Retourne la clé du projet Jira (ex: TFU)."""
    key = os.getenv("JIRA_PROJECT_KEY")
    if not key:
        raise EnvironmentError("JIRA_PROJECT_KEY non défini dans config/.env")
    return key


def get_max_results() -> int:
    """Retourne le nombre max de résultats par requête (défaut : 100)."""
    return int(os.getenv("JIRA_MAX_RESULTS", "100"))
