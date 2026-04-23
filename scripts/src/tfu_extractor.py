"""
tfu_extractor.py
----------------
Extraction des tickets Jira via des requêtes JQL prédéfinies.
Couvre les 3 axes du TFU : Avancement, Qualité, Causes.
"""

import pandas as pd
from jira import JIRA
from .jira_client import get_project_key, get_max_results


# Requêtes JQL du TFU – organisées par axe
JQL_QUERIES = {
    # Axe 1 : Avancement
    "tous_les_tests":      'project = "{key}" AND issuetype in (Task, "Test Case") ORDER BY created DESC',
    "tests_executes":      'project = "{key}" AND issuetype in (Task, "Test Case") AND status in (Passed, Failed, Blocked) ORDER BY updated DESC',
    "tests_en_cours":      'project = "{key}" AND issuetype in (Task, "Test Case") AND status = "In Progress" ORDER BY updated DESC',
    "tests_non_demarres":  'project = "{key}" AND issuetype in (Task, "Test Case") AND status = "To Do" ORDER BY created DESC',
    "tests_par_sprint":    'project = "{key}" AND issuetype in (Task, "Test Case") AND sprint in openSprints() ORDER BY sprint ASC',

    # Axe 2 : Qualité
    "tests_ok":            'project = "{key}" AND issuetype in (Task, "Test Case") AND status = Passed ORDER BY updated DESC',
    "tests_nok":           'project = "{key}" AND issuetype in (Task, "Test Case") AND status = Failed ORDER BY updated DESC',
    "tests_bloques":       'project = "{key}" AND issuetype in (Task, "Test Case") AND status = Blocked ORDER BY updated DESC',
    "bugs_ouverts":        'project = "{key}" AND issuetype = Bug AND status not in (Done, Closed, Resolved) ORDER BY priority DESC',
    "bugs_critiques":      'project = "{key}" AND issuetype = Bug AND priority in (Critical, Blocker) AND status not in (Done, Closed, Resolved) ORDER BY priority DESC',

    # Axe 3 : Causes
    "tests_nok_avec_bugs": 'project = "{key}" AND issuetype in (Task, "Test Case") AND status = Failed AND issueFunction in linkedIssuesOf("issuetype = Bug") ORDER BY updated DESC',
    "bugs_par_version":    'project = "{key}" AND issuetype = Bug AND affectedVersion is not EMPTY ORDER BY affectedVersion ASC',
    "bugs_par_composant":  'project = "{key}" AND issuetype = Bug AND component is not EMPTY ORDER BY component ASC',
    "tests_par_campagne":  'project = "{key}" AND issuetype in (Task, "Test Case") AND "Campaign ID" is not EMPTY ORDER BY "Campaign ID" ASC',
}


def _ticket_dict(issue) -> dict:
    """Convertit un ticket Jira en dictionnaire plat."""
    f = issue.fields

    def val(attr, defaut=None):
        return getattr(f, attr, defaut) or defaut

    return {
        "key":            issue.key,
        "summary":        val("summary", ""),
        "type":           str(val("issuetype", "")),
        "status":         str(val("status", "")),
        "priority":       str(val("priority", "")),
        "assignee":       str(val("assignee", "Non assigné")),
        "reporter":       str(val("reporter", "")),
        "created":        str(val("created", ""))[:10],
        "updated":        str(val("updated", ""))[:10],
        "labels":         ", ".join(val("labels", [])),
        "components":     ", ".join(c.name for c in val("components", [])),
        "versions":       ", ".join(v.name for v in val("versions", [])),
        "fix_versions":   ", ".join(v.name for v in val("fixVersions", [])),
        "parent":         getattr(getattr(f, "parent", None), "key", ""),
        # Champs personnalisés TFU (adapter les IDs selon votre Jira)
        "test_status":    str(getattr(f, "customfield_10100", "") or ""),
        "test_type":      str(getattr(f, "customfield_10101", "") or ""),
        "campaign_id":    str(getattr(f, "customfield_10102", "") or ""),
        "environment":    str(getattr(f, "customfield_10103", "") or ""),
        "device_produit": str(getattr(f, "customfield_10104", "") or ""),
        "version_testee": str(getattr(f, "customfield_10105", "") or ""),
    }


def extract_issues(client: JIRA, query_name: str) -> pd.DataFrame:
    """Exécute une requête JQL et retourne un DataFrame (pagination automatique)."""
    if query_name not in JQL_QUERIES:
        raise ValueError(f"Requête inconnue : '{query_name}'. Disponibles : {list(JQL_QUERIES.keys())}")

    project_key = get_project_key()
    max_results = get_max_results()
    jql         = JQL_QUERIES[query_name].format(key=project_key)
    tickets     = []
    start       = 0

    print(f"[Extraction] {query_name}...")
    while True:
        lot = client.search_issues(jql, startAt=start, maxResults=max_results)
        if not lot:
            break
        tickets.extend(_ticket_dict(t) for t in lot)
        start += len(lot)
        if len(lot) < max_results:
            break

    print(f"  → {len(tickets)} ticket(s) trouvé(s)")
    return pd.DataFrame(tickets) if tickets else pd.DataFrame()


def extract_all(client: JIRA) -> dict[str, pd.DataFrame]:
    """Exécute toutes les requêtes JQL et retourne un dictionnaire de DataFrames."""
    resultats = {}
    for nom in JQL_QUERIES:
        try:
            resultats[nom] = extract_issues(client, nom)
        except Exception as e:
            print(f"[AVERTISSEMENT] '{nom}' ignorée : {e}")
            resultats[nom] = pd.DataFrame()
    return resultats
