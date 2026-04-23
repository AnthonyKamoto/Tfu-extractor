# Référentiel des Requêtes JQL – TFU CCC

> Ces requêtes sont à créer dans **Jira → Filtres → Filtre avancé**.
> Remplacez `TFU` par la clé de votre projet.

---

## AXE 1 – Pilotage d'avancement

### Tous les tests de la campagne

```jql
project = "TFU" AND issuetype in (Task, "Test Case") ORDER BY created DESC
```

**Usage :** Vision complète du backlog de tests.

---

### Tests exécutés (tous statuts finaux)

```jql
project = "TFU" AND issuetype in (Task, "Test Case")
AND status in (Passed, Failed, Blocked)
ORDER BY updated DESC
```

**Usage :** Mesure de l'avancement réel de la campagne.

---

### Tests en cours d'exécution

```jql
project = "TFU" AND issuetype in (Task, "Test Case")
AND status = "In Progress"
ORDER BY updated DESC
```

---

### Tests non encore démarrés

```jql
project = "TFU" AND issuetype in (Task, "Test Case")
AND status = "To Do"
ORDER BY created ASC
```

---

### Tests du sprint en cours

```jql
project = "TFU" AND issuetype in (Task, "Test Case")
AND sprint in openSprints()
ORDER BY priority DESC
```

---

### Tests par campagne spécifique

```jql
project = "TFU" AND issuetype in (Task, "Test Case")
AND "Campaign ID" = "CAMP-001"
ORDER BY created ASC
```

---

### Tests par version testée

```jql
project = "TFU" AND issuetype in (Task, "Test Case")
AND "Version testée" = "2.0.0"
ORDER BY status ASC
```

---

## AXE 2 – Pilotage qualité

### Tests OK (Passed)

```jql
project = "TFU" AND issuetype in (Task, "Test Case")
AND status = Passed
ORDER BY updated DESC
```

---

### Tests NOK (Failed)

```jql
project = "TFU" AND issuetype in (Task, "Test Case")
AND status = Failed
ORDER BY updated DESC
```

**Indicateur clé :** Taux = (Tests NOK / Tests exécutés) × 100

---

### Tests bloqués

```jql
project = "TFU" AND issuetype in (Task, "Test Case")
AND status = Blocked
ORDER BY updated DESC
```

---

### Tous les bugs ouverts

```jql
project = "TFU" AND issuetype = Bug
AND status not in (Done, Closed, Resolved)
ORDER BY priority DESC
```

---

### Bugs critiques et bloquants uniquement

```jql
project = "TFU" AND issuetype = Bug
AND priority in (Critical, Blocker)
AND status not in (Done, Closed, Resolved)
ORDER BY created DESC
```

---

### Bugs créés cette semaine

```jql
project = "TFU" AND issuetype = Bug
AND created >= startOfWeek()
ORDER BY created DESC
```

---

### Bugs non assignés

```jql
project = "TFU" AND issuetype = Bug
AND assignee is EMPTY
AND status not in (Done, Closed, Resolved)
```

---

## AXE 3 – Pilotage des causes

### Tests NOK liés à un bug

```jql
project = "TFU" AND issuetype in (Task, "Test Case")
AND status = Failed
AND issueFunction in linkedIssuesOf("issuetype = Bug")
ORDER BY updated DESC
```

**Usage :** Corrélation directe tests/bugs.

---

### Bugs par version affectée

```jql
project = "TFU" AND issuetype = Bug
AND affectedVersion is not EMPTY
ORDER BY affectedVersion ASC
```

---

### Bugs par composant

```jql
project = "TFU" AND issuetype = Bug
AND component is not EMPTY
ORDER BY component ASC
```

**Usage :** Identification des composants les plus défectueux (heatmap).

---

### Bugs réouverts (tests échoués après correction)

```jql
project = "TFU" AND issuetype = Bug
AND status = Reopened
ORDER BY updated DESC
```

---

### Densité de bugs par Epic (campagne)

```jql
project = "TFU" AND issuetype = Bug
AND "Epic Link" = "TFU-1"
ORDER BY priority DESC
```

*(remplacer TFU-1 par la clé de votre Epic)*

---

## Filtres à sauvegarder dans Jira

| Nom du filtre | Requête JQL recommandée | Partager avec |
|--------------|------------------------|---------------|
| TFU – Tous les tests | `tous les tests exécutés` | Équipe VF |
| TFU – Tests NOK | `status = Failed` | Lead VF, Devs |
| TFU – Bugs critiques ouverts | `priority in (Critical, Blocker)` | Manager, Lead VF |
| TFU – Tests bloqués | `status = Blocked` | Équipe complète |
| TFU – Sprint en cours | `sprint in openSprints()` | Équipe VF |

---

## Taux de complétion (à calculer manuellement)

$$\text{Taux de complétion} = \frac{\text{Tests exécutés}}{\text{Total tests}} \times 100$$

$$\text{Taux de succès} = \frac{\text{Tests OK}}{\text{Tests exécutés}} \times 100$$

$$\text{Densité de bugs} = \frac{\text{Bugs ouverts}}{\text{Tests exécutés}} \times 100$$
