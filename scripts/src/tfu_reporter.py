"""
tfu_reporter.py
---------------
Génération du rapport Excel multi-onglets et des graphiques PNG du TFU.
"""

import os
from datetime import datetime
from pathlib import Path

import pandas as pd
import matplotlib
matplotlib.use("Agg")   # Mode sans affichage (génération de fichiers uniquement)
import matplotlib.pyplot as plt
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter
from dotenv import load_dotenv

from .tfu_analyzer import TFUMetrics

load_dotenv(Path(__file__).parent.parent / "config" / ".env")

# Palette de couleurs CCC
COULEURS = {
    "ok":       "4CAF50",   # Vert
    "nok":      "F44336",   # Rouge
    "bloque":   "FF9800",   # Orange
    "todo":     "9E9E9E",   # Gris
    "en_cours": "2196F3",   # Bleu
    "header":   "1565C0",   # Bleu foncé CCC
    "blanc":    "FFFFFF",
    "ligne_alt": "E3F2FD",  # Bleu très clair
}

# Correspondance statut Jira → couleur de fond
COULEUR_STATUT = {
    "passed":      COULEURS["ok"],
    "failed":      COULEURS["nok"],
    "blocked":     COULEURS["bloque"],
    "in progress": COULEURS["en_cours"],
    "to do":       COULEURS["todo"],
}


def _get_output_dir() -> Path:
    """Retourne le dossier de sortie des rapports (depuis .env ou défaut ../reports)."""
    base = os.getenv("REPORTS_OUTPUT_DIR", "../reports")
    path = Path(__file__).parent.parent / base
    path.mkdir(parents=True, exist_ok=True)
    return path


def _style_header(ws, row: int, nb_cols: int) -> None:
    """Applique le style d'en-tête bleu CCC à une ligne."""
    fill = PatternFill("solid", fgColor=COULEURS["header"])
    font = Font(bold=True, color=COULEURS["blanc"], size=11)
    for col in range(1, nb_cols + 1):
        cell = ws.cell(row=row, column=col)
        cell.fill = fill
        cell.font = font
        cell.alignment = Alignment(horizontal="center", vertical="center")


def _ajuster_largeurs(ws) -> None:
    """Redimensionne automatiquement les colonnes selon leur contenu."""
    for col in ws.columns:
        largeur = max((len(str(c.value or "")) for c in col), default=0)
        ws.column_dimensions[get_column_letter(col[0].column)].width = min(largeur + 4, 50)


# ── Onglet 1 : Tableau de bord ──

def _onglet_dashboard(wb, m: TFUMetrics) -> None:
    ws = wb.create_sheet("Tableau de Bord")
    ws["B2"] = "TFU – TABLEAU DE BORD CCC"
    ws["B2"].font = Font(bold=True, size=16, color=COULEURS["header"])
    ws["B3"] = f"Généré le {datetime.now().strftime('%d/%m/%Y à %H:%M')}"
    ws["B3"].font = Font(italic=True, size=10, color="555555")

    # Chaque entrée : (libellé, valeur ou None si c'est un titre de section, couleur)
    kpis = [
        ("── AXE 1 : AVANCEMENT ──",  None,                                    COULEURS["header"]),
        ("Total Tests",               m.total_tests,                            None),
        ("Tests Exécutés",            f"{m.tests_executes} ({m.taux_completion}%)", None),
        ("En Cours",                  m.tests_en_cours,                         None),
        ("À Faire",                   m.tests_a_faire,                          None),
        ("── AXE 2 : QUALITÉ ──",     None,                                    COULEURS["header"]),
        ("Tests OK",                  f"{m.tests_ok} ({m.taux_succes}%)",       COULEURS["ok"]),
        ("Tests NOK",                 f"{m.tests_nok} ({m.taux_echec}%)",       COULEURS["nok"]),
        ("Tests Bloqués",             f"{m.tests_bloques} ({m.taux_blocage}%)", COULEURS["bloque"]),
        ("Bugs Ouverts",              m.bugs_ouverts,                           None),
        ("Bugs Critiques",            m.bugs_critiques,                         COULEURS["nok"]),
        ("Densité Bugs",              f"{m.densite_bugs}%",                     None),
    ]

    for i, (label, valeur, couleur) in enumerate(kpis, start=5):
        est_titre = valeur is None
        ws.cell(row=i, column=2, value=label).font = Font(
            bold=True, size=11,
            color=couleur if (est_titre and couleur) else "000000"
        )
        if not est_titre:
            cell = ws.cell(row=i, column=3, value=valeur)
            if couleur:
                cell.fill = PatternFill("solid", fgColor=couleur)
                cell.font = Font(bold=True, size=12, color=COULEURS["blanc"])
            else:
                cell.font = Font(bold=True, size=12)

    ws.column_dimensions["B"].width = 30
    ws.column_dimensions["C"].width = 25


# ── Onglet 2 : Données brutes ──

def _onglet_donnees(wb, nom_onglet: str, df: pd.DataFrame) -> None:
    ws = wb.create_sheet(nom_onglet)

    if df.empty:
        ws["A1"] = "Aucune donnée disponible."
        return

    colonnes = list(df.columns)
    fill_alt = PatternFill("solid", fgColor=COULEURS["ligne_alt"])

    # Ligne d'en-tête
    for col_i, nom_col in enumerate(colonnes, start=1):
        ws.cell(row=1, column=col_i, value=nom_col.replace("_", " ").upper())
    _style_header(ws, 1, len(colonnes))

    # Données avec alternance de couleurs et coloration du statut
    for row_i, ligne in enumerate(df.itertuples(index=False), start=2):
        for col_i, valeur in enumerate(ligne, start=1):
            cell = ws.cell(row=row_i, column=col_i, value=str(valeur) if valeur is not None else "")
            if row_i % 2 == 0:
                cell.fill = fill_alt

        if "status" in colonnes:
            idx_status = colonnes.index("status") + 1
            statut = str(ws.cell(row=row_i, column=idx_status).value).lower()
            for cle, couleur in COULEUR_STATUT.items():
                if cle in statut:
                    ws.cell(row=row_i, column=idx_status).fill = PatternFill("solid", fgColor=couleur)
                    ws.cell(row=row_i, column=idx_status).font = Font(bold=True, color=COULEURS["blanc"])
                    break

    ws.freeze_panes = "A2"
    ws.auto_filter.ref = ws.dimensions
    _ajuster_largeurs(ws)


# ── Onglet 3 : KPIs détaillés ──

def _onglet_kpis(wb, m: TFUMetrics) -> None:
    ws = wb.create_sheet("KPIs Détaillés")

    sections = [
        ("Répartition des Statuts",   m.repartition_status),
        ("Répartition des Priorités", m.repartition_priorite),
        ("Répartition par Type",      m.repartition_type),
        ("Bugs par Version",          m.bugs_par_version),
        ("Bugs par Composant",        m.bugs_par_composant),
    ]

    ligne = 1
    for titre, data_dict in sections:
        if not data_dict:
            continue
        ws.cell(row=ligne, column=1, value=titre).font = Font(bold=True, size=12, color=COULEURS["header"])
        ligne += 1
        ws.cell(row=ligne, column=1, value="Valeur").font = Font(bold=True)
        ws.cell(row=ligne, column=2, value="Nombre").font = Font(bold=True)
        _style_header(ws, ligne, 2)
        ligne += 1

        for cle, nb in data_dict.items():
            ws.cell(row=ligne, column=1, value=str(cle))
            ws.cell(row=ligne, column=2, value=nb)
            ligne += 1

        ligne += 2  # Espace entre les sections

    _ajuster_largeurs(ws)


# ── Graphiques PNG ──

def generate_charts(m: TFUMetrics, output_dir: Path) -> list[Path]:
    """Génère les graphiques PNG et retourne leurs chemins."""
    generes = []

    # Graphique 1 : Camembert des statuts de tests
    if m.repartition_status:
        labels = list(m.repartition_status.keys())
        values = list(m.repartition_status.values())
        colors = [f"#{COULEUR_STATUT.get(l.lower(), 'BBBBBB')}" for l in labels]
        fig, ax = plt.subplots(figsize=(7, 5))
        ax.pie(values, labels=labels, colors=colors, autopct="%1.1f%%", startangle=140)
        ax.set_title("Répartition des Statuts de Tests", fontsize=13, fontweight="bold")
        chemin = output_dir / "statuts_tests.png"
        fig.savefig(chemin, bbox_inches="tight", dpi=120)
        plt.close(fig)
        generes.append(chemin)

    # Graphique 2 : Barres des indicateurs qualité
    fig, ax = plt.subplots(figsize=(7, 4))
    labels_bar = ["Tests OK", "Tests NOK", "Bloqués", "Bugs Ouverts"]
    values_bar = [m.tests_ok, m.tests_nok, m.tests_bloques, m.bugs_ouverts]
    colors_bar = [f"#{COULEURS['ok']}", f"#{COULEURS['nok']}", f"#{COULEURS['bloque']}", "#9C27B0"]
    barres = ax.bar(labels_bar, values_bar, color=colors_bar)
    ax.bar_label(barres, padding=3)
    ax.set_title("Indicateurs Qualité TFU", fontsize=13, fontweight="bold")
    ax.set_ylabel("Nombre de tickets")
    chemin = output_dir / "indicateurs_qualite.png"
    fig.savefig(chemin, bbox_inches="tight", dpi=120)
    plt.close(fig)
    generes.append(chemin)

    # Graphique 3 : Courbe d'évolution des bugs dans le temps
    if m.evolution_bugs:
        dates  = list(m.evolution_bugs.keys())
        compte = list(m.evolution_bugs.values())
        fig, ax = plt.subplots(figsize=(9, 4))
        ax.plot(dates, compte, marker="o", color=f"#{COULEURS['nok']}", linewidth=2)
        ax.fill_between(range(len(dates)), compte, alpha=0.2, color=f"#{COULEURS['nok']}")
        ax.set_xticks(range(len(dates)))
        ax.set_xticklabels(dates, rotation=45, ha="right", fontsize=8)
        ax.set_title("Évolution des Bugs par Date", fontsize=13, fontweight="bold")
        ax.set_ylabel("Bugs créés")
        ax.grid(axis="y", linestyle="--", alpha=0.5)
        chemin = output_dir / "evolution_bugs.png"
        fig.savefig(chemin, bbox_inches="tight", dpi=120)
        plt.close(fig)
        generes.append(chemin)

    print(f"[Graphiques] {len(generes)} graphique(s) générés dans {output_dir}")
    return generes


# ── Rapport principal ──

def generate_report(m: TFUMetrics, data: dict[str, pd.DataFrame]) -> Path:
    """Génère le rapport Excel complet + graphiques PNG. Retourne le chemin du fichier."""
    output_dir = _get_output_dir()
    timestamp  = datetime.now().strftime("%Y%m%d_%H%M%S")
    excel_path = output_dir / f"TFU_Rapport_{timestamp}.xlsx"

    wb = Workbook()
    del wb["Sheet"]   # Supprime la feuille vide par défaut

    _onglet_dashboard(wb, m)

    onglets_donnees = {
        "Tous les Tests":   "tous_les_tests",
        "Tests NOK":        "tests_nok",
        "Tests Bloqués":    "tests_bloques",
        "Bugs Ouverts":     "bugs_ouverts",
        "Tests par Sprint": "tests_par_sprint",
    }
    for nom_onglet, cle_query in onglets_donnees.items():
        _onglet_donnees(wb, nom_onglet, data.get(cle_query, pd.DataFrame()))

    _onglet_kpis(wb, m)

    wb.save(excel_path)
    print(f"[Rapport] Excel généré : {excel_path}")

    generate_charts(m, output_dir)
    return excel_path
