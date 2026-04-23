# Guide d'utilisation – TFU Python | CCC Anthony Kamoto

## Prérequis

- Python 3.10 ou supérieur
- Un compte Jira avec accès API (Cloud ou Server)
- Un token API Jira : <https://id.atlassian.com/manage-profile/security/api-tokens>

---

## Installation

### 1. Naviguer dans le dossier scripts

```powershell
cd scripts
```

### 2. Activer l'environnement virtuel

**Windows (PowerShell) :**

```powershell
.\venv\Scripts\activate
```

**Linux / Mac :**

```bash
source venv/bin/activate
```

> Vous verrez `(venv)` apparaître au début de votre ligne de commande.

### 3. Installer les dépendances

```powershell
pip install -r requirements.txt
```

### 4. Configurer les credentials Jira

Éditez le fichier `config/.env` avec vos informations :

```
JIRA_URL=https://votre-organisation.atlassian.net
JIRA_EMAIL=votre.email@exemple.com
JIRA_API_TOKEN=votre_token_api_ici
JIRA_PROJECT_KEY=TFU
```

---

## Utilisation

### Rapport complet (recommandé)

```powershell
python main.py
```

Génère un fichier Excel + des graphiques PNG dans le dossier `reports/`.

### Résumé dans le terminal uniquement

```powershell
python main.py --mode summary
```

### Extraction brute (sans analyse)

```powershell
python main.py --mode extract
```

### Requête JQL spécifique

```powershell
python main.py --query tests_nok
python main.py --query bugs_critiques
python main.py --query tests_bloques
```

### Voir toutes les requêtes disponibles

```powershell
python main.py --list-queries
```

---

## Fichiers générés

Après exécution, les fichiers suivants sont créés dans `reports/` :

| Fichier | Description |
|---------|-------------|
| `TFU_Rapport_AAAAMMJJ_HHMMSS.xlsx` | Rapport Excel complet (5 onglets) |
| `statuts_tests.png` | Camembert de répartition des statuts |
| `indicateurs_qualite.png` | Barres des KPIs qualité |
| `evolution_bugs.png` | Courbe temporelle des bugs |

### Contenu du rapport Excel

| Onglet | Contenu |
|--------|---------|
| Tableau de Bord | KPIs synthétiques des 3 axes |
| Tous les Tests | Liste complète avec coloration conditionnelle |
| Tests NOK | Tests échoués uniquement |
| Tests Bloqués | Tests bloqués uniquement |
| Bugs Ouverts | Bugs en cours avec priorités |
| Tests par Sprint | Tests du sprint actif |
| KPIs Détaillés | Répartitions par statut, priorité, composant |

---

## Dépannage

### Erreur : "Variables d'environnement manquantes"

→ Vérifiez que `config/.env` existe et contient toutes les variables requises.

### Erreur : "Échec de connexion à Jira"

→ Vérifiez votre token API (régénérez-le sur Atlassian si nécessaire).
→ Vérifiez que l'URL commence bien par `https://`.

### Erreur : "Requête inconnue"

→ Lancez `python main.py --list-queries` pour voir les noms valides.

### Les champs personnalisés sont vides

→ Les champs `customfield_10100` à `customfield_10105` sont des IDs par défaut.
→ Adaptez ces IDs dans `src/tfu_extractor.py` selon votre configuration Jira.
→ Pour trouver l'ID d'un champ : **Jira → Paramètres → Champs** → cliquez sur le champ → l'ID est dans l'URL.
