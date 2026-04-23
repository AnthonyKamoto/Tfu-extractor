"""
tfu_analyzer.py
---------------
Calcul des indicateurs clés du TFU (KPIs) sur 3 axes :
Avancement / Qualité / Causes.
"""

import pandas as pd
from dataclasses import dataclass, field


@dataclass
class TFUMetrics:
    """Tous les indicateurs du TFU regroupés en un objet."""

    # Axe 1 : Avancement
    total_tests:     int   = 0
    tests_executes:  int   = 0
    tests_en_cours:  int   = 0
    tests_a_faire:   int   = 0
    tests_ok:        int   = 0
    tests_nok:       int   = 0
    tests_bloques:   int   = 0
    taux_completion: float = 0.0   # % exécutés / total

    # Axe 2 : Qualité
    taux_succes:    float = 0.0   # % OK / exécutés
    taux_echec:     float = 0.0   # % NOK / exécutés
    taux_blocage:   float = 0.0   # % bloqués / exécutés
    bugs_ouverts:   int   = 0
    bugs_critiques: int   = 0
    densite_bugs:   float = 0.0   # bugs ouverts / tests exécutés

    # Axe 3 : Répartitions
    repartition_status:   dict = field(default_factory=dict)
    repartition_priorite: dict = field(default_factory=dict)
    repartition_type:     dict = field(default_factory=dict)
    bugs_par_version:     dict = field(default_factory=dict)
    bugs_par_composant:   dict = field(default_factory=dict)
    tests_par_campagne:   dict = field(default_factory=dict)
    evolution_bugs:       dict = field(default_factory=dict)


def _pct(num: int, den: int) -> float:
    """Calcule un pourcentage, retourne 0.0 si dénominateur nul."""
    return round(num / den * 100, 2) if den else 0.0


def compute_metrics(data: dict[str, pd.DataFrame]) -> TFUMetrics:
    """Calcule tous les KPIs TFU à partir des DataFrames extraits."""
    m = TFUMetrics()

    tests     = data.get("tous_les_tests", pd.DataFrame())
    bugs      = data.get("bugs_ouverts", pd.DataFrame())
    critiques = data.get("bugs_critiques", pd.DataFrame())

    # Axe 1 : Avancement
    if not tests.empty:
        statuts = tests["status"].str.strip().str.lower()

        m.total_tests    = len(tests)
        m.tests_ok       = int((statuts == "passed").sum())
        m.tests_nok      = int((statuts == "failed").sum())
        m.tests_bloques  = int((statuts == "blocked").sum())
        m.tests_en_cours = int((statuts == "in progress").sum())
        m.tests_a_faire  = int((statuts == "to do").sum())
        m.tests_executes = m.tests_ok + m.tests_nok + m.tests_bloques

        m.taux_completion    = _pct(m.tests_executes, m.total_tests)
        m.repartition_status = tests["status"].value_counts().to_dict()

        if "priority" in tests.columns:
            m.repartition_priorite = tests["priority"].value_counts().to_dict()
        if "type" in tests.columns:
            m.repartition_type = tests["type"].value_counts().to_dict()

    # Axe 2 : Qualité
    m.taux_succes  = _pct(m.tests_ok,      m.tests_executes)
    m.taux_echec   = _pct(m.tests_nok,     m.tests_executes)
    m.taux_blocage = _pct(m.tests_bloques, m.tests_executes)

    m.bugs_ouverts   = len(bugs)      if not bugs.empty      else 0
    m.bugs_critiques = len(critiques) if not critiques.empty else 0
    m.densite_bugs   = _pct(m.bugs_ouverts, m.tests_executes)

    # Axe 3 : Causes / Répartitions
    df_versions = data.get("bugs_par_version", pd.DataFrame())
    if not df_versions.empty and "versions" in df_versions.columns:
        m.bugs_par_version = df_versions["versions"].value_counts().to_dict()

    df_composants = data.get("bugs_par_composant", pd.DataFrame())
    if not df_composants.empty and "components" in df_composants.columns:
        m.bugs_par_composant = df_composants["components"].value_counts().to_dict()

    df_campagnes = data.get("tests_par_campagne", pd.DataFrame())
    if not df_campagnes.empty and "campaign_id" in df_campagnes.columns:
        m.tests_par_campagne = df_campagnes.groupby("campaign_id")["status"].value_counts().to_dict()

    # Évolution temporelle des bugs (créations par jour)
    if not bugs.empty and "created" in bugs.columns:
        dates = pd.to_datetime(bugs["created"], errors="coerce").dt.date
        m.evolution_bugs = {str(k): v for k, v in dates.value_counts().sort_index().items()}

    return m


def print_summary(m: TFUMetrics) -> None:
    """Affiche un résumé console des indicateurs TFU."""
    sep = "=" * 55
    print(f"\n{sep}")
    print("       TABLEAU DE BORD TFU – RÉSUMÉ EXÉCUTIF")
    print(sep)

    print("\n▶ AXE 1 – AVANCEMENT")
    print(f"  Total tests          : {m.total_tests}")
    print(f"  Tests exécutés       : {m.tests_executes} ({m.taux_completion}%)")
    print(f"  En cours             : {m.tests_en_cours}")
    print(f"  À faire              : {m.tests_a_faire}")

    print("\n▶ AXE 2 – QUALITÉ")
    print(f"  Tests OK (Passed)    : {m.tests_ok} ({m.taux_succes}%)")
    print(f"  Tests NOK (Failed)   : {m.tests_nok} ({m.taux_echec}%)")
    print(f"  Tests bloqués        : {m.tests_bloques} ({m.taux_blocage}%)")
    print(f"  Bugs ouverts         : {m.bugs_ouverts}")
    print(f"  Bugs critiques       : {m.bugs_critiques}")
    print(f"  Densité bugs         : {m.densite_bugs}%")

    print("\n▶ AXE 3 – RÉPARTITION STATUTS")
    for statut, nb in m.repartition_status.items():
        print(f"  {statut:<20} : {nb}")

    print(f"{sep}\n")
