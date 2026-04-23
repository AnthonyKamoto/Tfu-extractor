# Dashboards Jira et Automatisation – TFU CCC

---

## PARTIE 1 – Dashboards Jira

### Dashboard 1 : Vue Lead VF (Opérationnelle)

> Aller dans **Jira → Dashboards → Créer un tableau de bord**

#### Gadgets recommandés

| Gadget | Configuration | Indicateur |
|--------|--------------|-----------|
| **Statistiques de filtres** | Filtre : "TFU – Tous les tests" · Grouper par : Status | Répartition globale des statuts |
| **Graphique en secteurs** | Filtre : "Tests exécutés" · Champ : Status | % OK / NOK / Bloqué |
| **Créé vs Résolu** | Projet TFU · Type : Bug · Période : 30 jours | Tendance bugs créés vs fermés |
| **Problèmes en retard** | Filtre : "TFU – Tests NOK" | Liste des tests échoués |
| **Compte de filtres** | Filtre : "TFU – Bugs critiques ouverts" | Nombre de bugs critiques |
| **Activité récente** | Projet TFU | Dernières modifications |

---

### Dashboard 2 : Vue Manager (Qualité)

| Gadget | Configuration |
|--------|--------------|
| **Graphique en barres** | Tests OK / NOK / Bloqués par sprint |
| **Burndown chart** | Sprint VF en cours |
| **Statistiques de filtres** | Bugs ouverts par priorité |
| **Texte HTML** | KPIs clés (taux de succès calculé manuellement) |
| **Roadmap** | Progression des Epics (campagnes) |

---

### Dashboard 3 : Vue Équipe (Sprint quotidien)

| Gadget | Configuration |
|--------|--------------|
| **Tableau (Assigned to me)** | Tests et bugs assignés à l'utilisateur connecté |
| **Créé vs Résolu** | Cette semaine seulement |
| **Graphique Sprint** | Sprint actif |
| **Problèmes en retard** | Mes tests bloqués |

---

## PARTIE 2 – Automatisation Jira

> Aller dans : **Paramètres du projet → Automatisation**

---

### Règle 1 : Créer un Bug automatiquement quand un test échoue

**Déclencheur :** Ticket mis à jour → Statut passe à `Failed`
**Condition :** Type de ticket est `Task` ou `Test Case`
**Action :**

1. Créer un sous-ticket de type `Bug`
2. Résumé : `[BUG] {{issue.summary}}`
3. Description : `Bug détecté suite à l'échec du test {{issue.key}}`
4. Lier le bug au test : type de lien `"is caused by"`
5. Assigner au reporter du test

```
Déclencheur : Transition de statut → → Passed/Failed/Blocked
Condition   : issuetype IN ("Task", "Test Case") AND status = Failed
Action      : Créer ticket (Bug) + Créer lien vers ticket parent
```

---

### Règle 2 : Notification automatique sur bug critique

**Déclencheur :** Ticket créé
**Condition :** Type = `Bug` ET Priorité = `Critical` ou `Blocker`
**Action :**

1. Envoyer un email au Lead VF
2. Mettre à jour le champ `Severity` = `Critical`
3. Ajouter le label `critical-bug`

---

### Règle 3 : Transition automatique de la Story quand tous les tests sont OK

**Déclencheur :** Ticket enfant mis à jour
**Condition :** Tous les sous-tickets ont le statut `Passed`
**Action :** Passer la Story en statut `Done`

```
Déclencheur : Sous-ticket mis à jour
Condition   : Tous les sous-tickets ont status = Passed
Action      : Transition du parent → Done
```

---

### Règle 4 : Rappel pour tests bloqués depuis plus de 2 jours

**Déclencheur :** Planifié (tous les jours à 9h00)
**Condition :** `status = Blocked AND updated <= -2d`
**Action :** Envoyer un email de rappel à l'assigné + commentaire automatique

---

### Règle 5 : Clôture automatique des bugs résolus non vérifiés

**Déclencheur :** Planifié (tous les lundis)
**Condition :** `status = "In Review" AND updated <= -7d`
**Action :** Transition → `Done` + commentaire "Clôturé automatiquement après 7 jours sans activité"

---

## PARTIE 3 – Workflows avancés

### Transitions de statut pour Test Cases

```
To Do
  │
  ▼ (En cours d'exécution)
In Progress
  │
  ├──► Passed     (Validé par le testeur)
  │
  ├──► Failed     (Crée automatiquement un Bug via règle d'automatisation)
  │
  └──► Blocked    (Déclenche une notification au Lead VF)
```

### Transitions de statut pour Bugs

```
Open
  ▼
In Progress   (assigné à un développeur)
  ▼
In Review     (correction déployée, en attente de re-test)
  ▼
Done          (re-test OK par le testeur)
  
  OU
  
In Review → Reopened (si le re-test échoue → relance le cycle)
```
