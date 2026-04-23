# TFU – Test Follow-Up Update

### Projet de formation CCC | Anthony Kamoto | Niveau 5

Système complet de pilotage de la Validation Fonctionnelle (VF) basé sur **Jira** et **Python**.

---

## Structure du projet

```
Projet_N5_CCC_Anthony_Kamoto/
├── presentation_projet.md        # Cahier des charges CCC
├── .gitignore
├── docs/
│   ├── 01_architecture_TFU.md   # Architecture et flux de données
│   ├── 02_structuration_jira.md # Types de tickets, champs, workflows
│   ├── 03_requetes_JQL.md       # Référentiel complet des requêtes JQL
│   ├── 04_dashboards_et_automatisation.md
│   └── 05_guide_utilisation.md  # Guide d'utilisation Python
├── scripts/
│   ├── venv/                    # Environnement virtuel Python
│   ├── config/
│   │   ├── .env                 # Credentials (à remplir, non versionné)
│   │   └── .env.example         # Modèle de configuration
│   ├── src/
│   │   ├── jira_client.py       # Connexion à l'API Jira
│   │   ├── tfu_extractor.py     # 13 requêtes JQL + extraction DataFrames
│   │   ├── tfu_analyzer.py      # Calcul des 12 KPIs (3 axes)
│   │   └── tfu_reporter.py      # Export Excel + 3 graphiques PNG
│   ├── main.py                  # CLI principale
│   └── requirements.txt
└── reports/                     # Rapports générés (Excel + PNG)
```

---

## Démarrage rapide

```powershell
# 1. Aller dans le dossier scripts
cd scripts

# 2. Activer le virtualenv
.\venv\Scripts\activate

# 3. Installer les dépendances
pip install -r requirements.txt

# 4. Configurer vos credentials Jira dans config/.env

# 5. Lancer le rapport complet
python main.py
```

---

## Les 3 niveaux du TFU

| Niveau | Description | Statut |
|--------|-------------|--------|
| **Niveau 1** | Structuration Jira + JQL + Dashboards | Documenté dans `docs/` |
| **Niveau 2** | Automatisation Jira (règles, workflows) | Documenté dans `docs/04_...` |
| **Niveau 3** | Python : extraction API + analyse + rapports Excel | Implémenté dans `scripts/` |

---

## Indicateurs calculés (KPIs)

### Axe 1 – Avancement

- Taux de complétion des tests
- Répartition To Do / In Progress / Exécutés

### Axe 2 – Qualité

- Taux de succès (% Passed)
- Taux d'échec (% Failed)
- Densité de bugs (bugs / tests exécutés)
- Nombre de bugs critiques ouverts

### Axe 3 – Causes

- Répartition des bugs par version
- Répartition des bugs par composant
- Évolution temporelle des bugs créés
- Corrélation tests NOK ↔ bugs

---

## Requêtes JQL incluses (13 requêtes)

| Catégorie | Requêtes |
|-----------|---------|
| Avancement | tous_les_tests · tests_executes · tests_en_cours · tests_non_demarres · tests_par_sprint |
| Qualité | tests_ok · tests_nok · tests_bloques · bugs_ouverts · bugs_critiques |
| Causes | tests_nok_avec_bugs · bugs_par_version · bugs_par_composant · tests_par_campagne |

---

## Technologies utilisées

| Technologie | Rôle |
|------------|------|
| **Jira** (Cloud ou Server) | Outil de ticketing principal |
| **JQL** | Langage de requête Jira |
| **Python 3.10+** | Scripting et analyse |
| **jira** (lib Python) | Connexion API REST Jira |
| **pandas** | Manipulation des données |
| **openpyxl** | Génération Excel |
| **matplotlib / seaborn** | Graphiques |
| **python-dotenv** | Gestion sécurisée des credentials |

---

## Documentation

- [Architecture TFU](docs/01_architecture_TFU.md)
- [Structuration Jira](docs/02_structuration_jira.md)
- [Requêtes JQL](docs/03_requetes_JQL.md)
- [Dashboards & Automatisation](docs/04_dashboards_et_automatisation.md)
- [Guide d'utilisation Python](docs/05_guide_utilisation.md)
