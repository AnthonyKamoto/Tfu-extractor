# Structuration du Projet Jira – TFU CCC

## 1. Création du projet

**Type de projet recommandé :** `Scrum` (gestion par sprints)
**Clé du projet :** `TFU` (à adapter selon la convention de votre organisation)
**Template :** Software Development

---

## 2. Types de tickets (Issue Types)

| Type | Rôle dans le TFU | Hiérarchie |
|------|-----------------|-----------|
| **Epic** | Campagne de test ou projet complet | Niveau 1 (parent) |
| **Story** | Fonctionnalité à tester | Niveau 2 |
| **Task / Test Case** | Cas de test unitaire | Niveau 3 (enfant de Story) |
| **Bug** | Anomalie détectée lors d'un test | Transversal (lié à Task) |

### Configuration des liens entre tickets

- Type de lien à créer : `"is tested by"` / `"tests"`
- Permet de relier un **Test Case** (Failed) à son **Bug** correspondant

---

## 3. Champs personnalisés à créer

> Aller dans : **Paramètres Jira → Champs → Créer un champ**

| Nom du champ | Type | Valeurs possibles | Utilisé sur |
|-------------|------|------------------|-------------|
| `Test Status` | Liste déroulante | OK · NOK · BLOCKED | Task, Test Case |
| `Test Type` | Liste déroulante | Manuel · Automatisé | Task, Test Case |
| `Campaign ID` | Texte court | (libre, ex: CAMP-001) | Task, Test Case, Story |
| `Severity` | Liste déroulante | Critical · Major · Minor · Trivial | Bug |
| `Environment` | Liste déroulante | Production · Staging · Dev · Test | Bug, Task |
| `Device / Produit` | Texte court | (libre) | Bug, Task |
| `Version testée` | Texte court | (ex: 1.4.2) | Task, Bug |

---

## 4. Configuration des Workflows

### Workflow pour les Test Cases

```
[To Do] ──► [In Progress] ──► [Passed]
                │
                └──────────────► [Failed] ──► (crée automatiquement un Bug)
                │
                └──────────────► [Blocked]
```

### Workflow pour les Bugs

```
[Open] ──► [In Progress] ──► [In Review] ──► [Done / Resolved]
                                                │
                                                └──► [Reopened] (si le test échoue à nouveau)
```

---

## 5. Organisation du backlog VF

### Structure recommandée des Epics (campagnes)

```
Epic : [CAMP-001] Campagne Q1 2026
  ├── Story : Tests fonctionnels module Login
  │     ├── Task : TC-001 – Connexion avec identifiants valides
  │     ├── Task : TC-002 – Connexion avec mot de passe incorrect
  │     └── Task : TC-003 – Réinitialisation du mot de passe
  ├── Story : Tests de performance API
  │     └── Task : TC-010 – Temps de réponse < 200ms sous charge
  └── Story : Tests de régression v2.0
        └── ...
```

### Convention de nommage

- **Epic :** `[CAMP-XXX] Nom de la campagne – Version – Date`
- **Story :** `[Feature] Nom de la fonctionnalité testée`
- **Test Case :** `TC-XXX – Description courte du cas de test`
- **Bug :** `BUG – [Composant] Description de l'anomalie`

---

## 6. Configuration des sprints VF

- Durée recommandée : **2 semaines**
- Nommage : `Sprint VF – Campagne XXX – Semaine YY`
- Capacité : Inclure uniquement les Test Cases de la campagne en cours
- Cérémonies : Sprint planning VF · Daily bug review · Rétrospective qualité

---

## 7. Paramétrage des permissions

| Rôle | Permissions suggérées |
|------|-----------------------|
| Lead VF | Créer, modifier, supprimer tous les types de tickets |
| Testeur | Créer et modifier Task/Bug, lire tout |
| Développeur | Lire tout, modifier les Bugs qui lui sont assignés |
| Manager | Lecture seule + accès aux dashboards |
