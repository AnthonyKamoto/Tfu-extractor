"""
main.py
-------
Point d'entrée du système TFU (Test Follow-Up Update).

Exemples d'utilisation :
    python main.py                        → Rapport Excel complet
    python main.py --mode summary         → Résumé console uniquement
    python main.py --mode extract         → Données brutes sans rapport
    python main.py --query tests_nok      → Une seule requête JQL
    python main.py --list-queries         → Affiche toutes les requêtes disponibles
"""

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from src.jira_client import get_jira_client
from src.tfu_extractor import extract_all, extract_issues, JQL_QUERIES
from src.tfu_analyzer import compute_metrics, print_summary
from src.tfu_reporter import generate_report


def parse_args():
    parser = argparse.ArgumentParser(
        description="TFU – Test Follow-Up Update | CCC Anthony Kamoto",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument(
        "--mode",
        choices=["full", "summary", "extract"],
        default="full",
        help="Mode d'exécution (défaut : full = rapport Excel complet)",
    )
    parser.add_argument(
        "--query",
        type=str,
        help="Nom d'une requête JQL spécifique à exécuter",
    )
    parser.add_argument(
        "--list-queries",
        action="store_true",
        help="Affiche la liste de toutes les requêtes disponibles et quitte",
    )
    return parser.parse_args()


def main():
    args = parse_args()

    # Afficher la liste des requêtes et quitter
    if args.list_queries:
        print("\nRequêtes JQL disponibles :\n")
        for nom, jql in JQL_QUERIES.items():
            print(f"  {nom:<30} → {jql[:60]}...")
        return

    print("=" * 55)
    print("   TFU – TEST FOLLOW-UP UPDATE | CCC Anthony Kamoto")
    print("=" * 55)

    # Connexion Jira
    try:
        client = get_jira_client()
    except Exception as e:
        print(f"\n[ERREUR] Connexion impossible : {e}")
        sys.exit(1)

    # Mode : requête unique
    if args.query:
        df = extract_issues(client, args.query)
        print(df.to_string(index=False) if not df.empty else "Aucun résultat.")
        return

    # Extraction complète
    print("\n[1/3] Extraction des données Jira...")
    data = extract_all(client)

    # Mode : données brutes uniquement
    if args.mode == "extract":
        for nom, df in data.items():
            print(f"\n[{nom}] → {len(df)} ticket(s)")
            if not df.empty:
                print(df[["key", "summary", "status", "type"]].to_string(index=False))
        return

    # Analyse des KPIs
    print("\n[2/3] Calcul des indicateurs KPIs...")
    metrics = compute_metrics(data)
    print_summary(metrics)

    if args.mode == "summary":
        return

    # Génération du rapport Excel + graphiques
    print("\n[3/3] Génération du rapport Excel et des graphiques...")
    rapport = generate_report(metrics, data)
    print(f"\n✔ Rapport : {rapport}")
    print("✔ Graphiques : reports/\n")


if __name__ == "__main__":
    main()
