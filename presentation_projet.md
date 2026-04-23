
## Children Coding Club

# PROJET

#### Projet de formation des formateurs

```
Mise en place d’un système TFU (Test
Follow-Up Update) automatisé basé sur Jira
```

**1. Contexte du projet**

Dans les activités de **Validation Fonctionnelle (VF)** , le suivi des essais, des anomalies et
de l’avancement des campagnes de test repose souvent sur une utilisation partielle ou
non structurée des outils de ticketing comme Jira.

Actuellement, les limites observées dans de nombreux environnements VF sont :

- Un suivi centré uniquement sur les bugs,
- Une absence de vision consolidée de l’avancement des tests,
- Un manque de structuration des campagnes (tests, lots, campagnes),
- Une difficulté à relier les tests aux anomalies,
- Un pilotage limité des indicateurs qualité,
- Une exploitation insuffisante des requêtes JQL et des dashboards.

Dans ce contexte, la Fondation CCC souhaite former ses formateurs à la conception
d’un **système TFU (Test Follow-Up Update)** permettant de :

- Structurer l’activité VF dans Jira,
- Automatiser le suivi des tests et anomalies,
- Produire des rapports exploitables en temps réel,
- Mettre en place un pilotage opérationnel et qualité de l’activité.
**2. Objectif général du projet**

Concevoir et déployer un **système complet de pilotage VF dans Jira** , basé sur :

- Une structuration des tickets (tests, bugs, campagnes),
- L’utilisation avancée des requêtes JQL,
- La création de dashboards personnalisés,
- La génération de rapports automatisés,
- L’intégration possible de scripts Python pour enrichir les analyses.
**3. Vision CCC du TFU**

Le TFU doit permettre de passer :

D’un simple suivi de tickets à un **pilotage global de l’activité VF** selon 3 axes :

**1. Pilotage d’avancement**

- Progression des campagnes de test
- Taux de complétion
- Suivi des sprints VF
**2. Pilotage qualité**
- Taux de succès des tests
- Nombre de tests NOK
- Densité de bugs
**3. Pilotage des causes**
- Analyse des anomalies
- Corrélation tests / bugs
- Identification des points critiques produit / système
**4. Périmètre fonctionnel du TFU**

Le système devra intégrer :

**4.1 Structuration Jira**

**Types de tickets**

- Epic : Campagne de test / Projet
- Story : Fonctionnalité à tester
- Task / Test Case : Cas de test
- Bug : Anomalie

**Champs personnalisés à prévoir**

- Test Status (OK / NOK / BLOCKED)
- Test Type (manuel / auto)
- Campaign ID
- Severity
- Priority
- Environment
- Device / Produit
- Version testée
- RBW (si applicable au contexte technique)

**4.2 Organisation agile**

- Backlog VF structuré
- Sprints dédiés aux campagnes de test
- Suivi des tickets par statut
- Lien entre tests et bugs

**4.3 Requêtes JQL (cœur du TFU)**

Les formateurs devront construire des requêtes permettant :

- L’extraction des tests exécutés
- Le suivi des tests NOK
- La détection des tests bloqués
- La corrélation tests / bugs
- Le suivi par version
- Le suivi par campagne
**5. Architecture globale du TFU**

**Niveau 1 – 100 % Jira**

- JQL
- Dashboards
- Gadgets Jira
- Filtres sauvegardés

**Niveau 2 – Jira + automatisation**

- Automatisation Jira (règles)
- Notifications
- Workflows personnalisés

**Niveau 3 – Jira + Python**

- Extraction via API Jira
- Génération de rapports avancés
- Analyse statistique
- Export Excel / CSV
- Dashboards externes

**6. Niveau 1 – TFU opérationnel dans Jira**

**Objectif**

Mettre en place un système complet de suivi VF directement dans Jira.

**Travaux attendus**

**Structuration du projet**

- Création des Epics (campagnes)
- Structuration backlog VF
- Création des tickets tests

**Mise en place des workflows**

- Statut des tests :

```
✓ To Do
```
```
✓ In Progress
```
```
✓ Passed
✓ Failed
```
```
✓ Blocked
```
**Création des filtres JQL**

Exemples attendus :

- Tous les tests exécutés
- Tests NOK
- Tests bloqués
- Bugs ouverts liés aux tests
- Tests par sprint
- Tests par campagne

**Création de dashboards**

Les dashboards devront intégrer :

- Gadgets de suivi des tickets
- Graphiques de répartition
- Indicateurs clés

**Résultat attendu**

Un espace Jira permettant :

- De suivre les tests en temps réel
- D’identifier les problèmes rapidement
- De piloter une campagne VF
**7. Niveau 2 – TFU avancé et automatisé**

**Objectif**

Automatiser le suivi et enrichir l’analyse.

**Travaux attendus**

**Automatisation Jira**

- Transition automatique de statut
- Création automatique de bugs à partir de tests NOK
- Notifications intelligentes

**Structuration avancée des données**

- Normalisation des champs
- Gestion des versions
- Gestion multi-produits

**Dashboards avancés**

Création de dashboards incluant :

- Taux de réussite des tests
- Évolution des anomalies
- Analyse par version
- heatmap des défauts

**Résultat attendu**

Un TFU automatisé permettant :

- Un suivi sans intervention manuelle lourde
- Une vision consolidée des tests
- Un pilotage qualité efficace

**8. Niveau 3 – TFU enrichi avec Python**

**Objectif**

Étendre les capacités de Jira avec des analyses avancées.

**Travaux attendus**

**Connexion à Jira via API**

- Authentification
- Extraction des tickets

**Traitement des données**

- Nettoyage
- Structuration
- Enrichissement

**Analyse avancée**

- Taux de succès
- Distribution des erreurs
- Tendances temporelles
- Corrélations

**Génération de rapports**

- Export Excel
- Tableaux synthétiques
- Graphiques

**Résultat attendu**

Un système permettant :

- Une analyse avancée des données VF
- Une génération automatique de rapports
- Une aide à la décision
**9. Livrables attendus**

**Configuration Jira**

- Projet structuré
- Workflows configurés

- Champs personnalisés
- Filtres JQL

**Dashboards**

- Dashboards opérationnels
- Gadgets pertinents
- Indicateurs clés visibles

**Automatisation**

- Règles Jira documentées
- Scénarios automatisés

**Scripts (niveau avancé)**

- Scripts Python fonctionnels
- Documentation d’utilisation

**Documentation globale**

- Architecture TFU
- Guide d’utilisation
- Guide d’administration

**Démonstration finale**

- Présentation du TFU
- Démonstration live Jira
- Analyse des résultats
**10. Planning recommandé**

**Phase 1 – Cadrage**

- Compréhension du besoin VF
- Définition du modèle TFU

**Phase 2 – Structuration Jira**

- Création projet
- Définition des types de tickets
- Création backlog

**Phase 3 – JQL et dashboards**

- Création filtres
- Création dashboards

**Phase 4 – Automatisation**

- Règles Jira
- Workflows avancés

**Phase 5 – Extension Python**

- Extraction API
- Analyse des données

**Phase 6 – Finalisation**

- Documentation
- Démonstration
**11. Critères d’évaluation**

**Structuration Jira**

Qualité de l’organisation du projet.

**Maîtrise JQL**

Pertinence et efficacité des requêtes.

**Qualité des dashboards**

Lisibilité et utilité des indicateurs.

**Automatisation**

Capacité à réduire les actions manuelles.

**Analyse des données**

Pertinence des indicateurs produits.

**Documentation**

Clarté et exploitabilité.

**Présentation**

Capacité à démontrer la valeur du TFU.

**12. Guide global CCC**

Les équipes devront respecter les principes suivants :

1. **Penser en système et non en tickets isolés**
2. **Structurer avant d’automatiser**
3. **Automatiser uniquement ce qui est maîtrisé**
4. **Construire des indicateurs utiles à la décision**
5. **Garantir la lisibilité pour un responsable de laboratoire**
6. **Tester le TFU sur un cas réel**
7. **Documenter pour une réutilisation future**



