# Architecture Globale du TFU (Test Follow-Up Update)

## Vue d'ensemble

Le TFU (Test Follow-Up Update) est un système de pilotage de la Validation Fonctionnelle (VF) construit en 3 niveaux progressifs.

```
┌──────────────────────────────────────────────────────────────┐
│                    NIVEAU 3 – Python + API                   │
│   Extraction → Nettoyage → Analyse → Rapports Excel/PNG      │
├──────────────────────────────────────────────────────────────┤
│                  NIVEAU 2 – Jira Automatisé                  │
│    Workflows avancés · Règles d'automatisation · Alertes     │
├──────────────────────────────────────────────────────────────┤
│                  NIVEAU 1 – Jira natif                       │
│        Tickets · JQL · Dashboards · Filtres sauvegardés      │
└──────────────────────────────────────────────────────────────┘
```

---

## Les 3 axes de pilotage

| Axe | Indicateur principal | Outils |
|-----|---------------------|--------|
| **Avancement** | Taux de complétion, sprint burndown | Jira board, filtres JQL |
| **Qualité** | Taux de succès, densité de bugs | Dashboards, JQL, Python |
| **Causes** | Corrélations tests/bugs, points critiques | JQL avancé, Python pandas |

---

## Architecture des données

```
Epic (Campagne de test)
  └── Story (Fonctionnalité à tester)
        ├── Task / Test Case (Cas de test individuel)
        │     ├── Statut : To Do → In Progress → Passed / Failed / Blocked
        │     └── Lié à → Bug (si le test échoue)
        └── Bug (Anomalie détectée)
              └── Champs : Severity · Priority · Version · Composant
```

---

## Structure du projet Python

```
scripts/
├── venv/                  # Environnement virtuel Python (ne pas versionner)
├── config/
│   ├── .env               # Credentials Jira (ne pas versionner)
│   └── .env.example       # Modèle de configuration
├── src/
│   ├── __init__.py
│   ├── jira_client.py     # Connexion API Jira
│   ├── tfu_extractor.py   # Requêtes JQL + extraction DataFrames
│   ├── tfu_analyzer.py    # Calcul des KPIs (3 axes)
│   └── tfu_reporter.py    # Export Excel multi-onglets + graphiques PNG
├── main.py                # Point d'entrée CLI
└── requirements.txt       # Dépendances Python
reports/                   # Rapports générés (Excel + PNG)
docs/                      # Documentation du projet
```

---

## Flux de données

```
Jira API
   │
   ▼
tfu_extractor.py   ←── Requêtes JQL (13 requêtes prédéfinies)
   │
   ▼ DataFrames pandas
tfu_analyzer.py    ←── Calcul : taux, densités, répartitions
   │
   ▼ TFUMetrics
tfu_reporter.py    ──► Excel multi-onglets (Tableau de bord · Données brutes · KPIs)
                   ──► Graphiques PNG (camembert statuts · barres qualité · courbe bugs)
```

---

## Sécurité

- Les credentials Jira sont stockés dans `config/.env` (jamais versionné via `.gitignore`)
- L'authentification utilise l'API Token Jira (jamais le mot de passe en clair)
- Toutes les connexions utilisent HTTPS (verify=True)
