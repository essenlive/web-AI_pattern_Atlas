#!/usr/bin/env python3
"""Calcule le classement des motifs à partir des votes.

Principe du vote : chaque motif a une issue GitHub dédiée (champ vote.issue).
Sur cette issue, on vote avec les réactions :
  +1 (pouce levé)  = « je confirme, c'est un vrai indice d'IA générative »
  -1 (pouce baissé) = « pas un indice fiable, trop répandu chez les humains »
On ne vote PAS sur la beauté ou la laideur du motif.

Le score utilisé pour trier est la borne basse de l'intervalle de Wilson
(95 %) : un motif avec 9 pour et 1 contre passe devant un motif avec 1 pour
et 0 contre. On évite ainsi qu'une poignée de votes suffise à dominer.

Usage :
  GITHUB_TOKEN=... python scripts/classement.py essenlive/web-AI_pattern_Atlas
  python scripts/classement.py --votes votes.json   # hors ligne, pour tester
Écrit data/classement.json.
"""
from __future__ import annotations

import argparse
import json
import math
import os
import sys
import urllib.request
from pathlib import Path

import yaml

RACINE = Path(__file__).resolve().parent.parent


def wilson(pour: int, contre: int, z: float = 1.96) -> float:
    n = pour + contre
    if n == 0:
        return 0.0
    p = pour / n
    centre = p + z * z / (2 * n)
    marge = z * math.sqrt((p * (1 - p) + z * z / (4 * n)) / n)
    return (centre - marge) / (1 + z * z / n)


def lire_motifs() -> list[dict]:
    motifs = []
    for chemin in sorted((RACINE / "motifs").rglob("*.yaml")):
        doc = yaml.safe_load(chemin.read_text("utf-8"))
        motifs.append(doc)
    return motifs


def votes_github(depot: str, issue: int, jeton: str | None) -> tuple[int, int]:
    req = urllib.request.Request(
        f"https://api.github.com/repos/{depot}/issues/{issue}",
        headers={"Accept": "application/vnd.github+json", "User-Agent": "atlas-motifs-ia"},
    )
    if jeton:
        req.add_header("Authorization", f"Bearer {jeton}")
    with urllib.request.urlopen(req, timeout=20) as r:
        reactions = json.load(r).get("reactions", {})
    return int(reactions.get("+1", 0)), int(reactions.get("-1", 0))


def classer(motifs: list[dict], source_votes) -> list[dict]:
    lignes = []
    for m in motifs:
        issue = (m.get("vote") or {}).get("issue")
        pour, contre = source_votes(m["id"], issue)
        lignes.append({
            "id": m["id"],
            "titre": m["titre"],
            "supports": m["supports"],
            "signal_editorial": m["signal"],
            "statut": m["statut"],
            "issue": issue,
            "pour": pour,
            "contre": contre,
            "score": round(wilson(pour, contre), 4),
        })
    lignes.sort(key=lambda l: (-l["score"], -(l["pour"] + l["contre"]), l["id"]))
    for rang, l in enumerate(lignes, 1):
        l["rang"] = rang
    return lignes


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("depot", nargs="?", help="propriétaire/nom du dépôt GitHub")
    ap.add_argument("--votes", type=Path, help="JSON {id_motif: [pour, contre]} pour un calcul hors ligne")
    args = ap.parse_args()

    if args.votes:
        table = json.loads(args.votes.read_text("utf-8"))
        source = lambda ident, _issue: tuple(table.get(ident, (0, 0)))
    elif args.depot:
        jeton = os.environ.get("GITHUB_TOKEN")
        source = lambda _ident, issue: votes_github(args.depot, issue, jeton) if issue else (0, 0)
    else:
        ap.error("indique un dépôt GitHub ou --votes")

    lignes = classer(lire_motifs(), source)
    sortie = RACINE / "data" / "classement.json"
    sortie.parent.mkdir(exist_ok=True)
    sortie.write_text(json.dumps(lignes, ensure_ascii=False, indent=2) + "\n", "utf-8")
    print(f"{len(lignes)} motifs classés dans {sortie.relative_to(RACINE)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
