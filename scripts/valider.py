#!/usr/bin/env python3
"""Valide tous les motifs et observations du dépôt.

Vérifie :
  - la conformité au schéma JSON ;
  - que le nom du fichier correspond à l'id ;
  - qu'un motif sans source reste au statut "propose" ;
  - que les références (voir_aussi, motifs d'une observation) existent ;
  - l'absence de données identifiantes dans les exemples et extraits
    (adresses mail, URL, @identifiants, numéros de téléphone).

Usage : python scripts/valider.py [racine_du_depot]
Code de sortie 0 si tout est valide, 1 sinon.
"""
from __future__ import annotations

import datetime as dt
import json
import re
import sys
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator

IDENTIFIANTS = {
    "adresse mail": re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+"),
    "URL": re.compile(r"https?://|www\.", re.IGNORECASE),
    "@identifiant": re.compile(r"(?<![\w.])@[A-Za-z0-9_]{2,}"),
    "numéro de téléphone": re.compile(r"(?:\+?\d[\s.-]?){9,}"),
}


def normaliser(obj):
    """YAML transforme les dates en objets date : on les remet en texte."""
    if isinstance(obj, dict):
        return {k: normaliser(v) for k, v in obj.items()}
    if isinstance(obj, list):
        return [normaliser(v) for v in obj]
    if isinstance(obj, (dt.date, dt.datetime)):
        return obj.isoformat()
    return obj


def charger(chemin: Path):
    with chemin.open(encoding="utf-8") as f:
        return normaliser(yaml.safe_load(f))


def textes_libres(doc: dict, type_doc: str) -> list[tuple[str, str]]:
    """Champs où un contributeur colle du contenu observé."""
    champs = []
    if type_doc == "motif":
        for i, ex in enumerate(doc.get("exemples", [])):
            for cle in ("contenu", "version_humaine", "alt"):
                if cle in ex:
                    champs.append((f"exemples[{i}].{cle}", ex[cle]))
            for j, a in enumerate(ex.get("annotations", [])):
                champs.append((f"exemples[{i}].annotations[{j}]", a))
    else:
        for cle in ("extrait", "description", "contexte"):
            if cle in doc:
                champs.append((cle, doc[cle]))
    return champs


def main(racine: Path) -> int:
    schemas = {
        "motif": Draft202012Validator(json.loads((racine / "schema/motif.schema.json").read_text("utf-8"))),
        "observation": Draft202012Validator(json.loads((racine / "schema/observation.schema.json").read_text("utf-8"))),
    }
    erreurs: list[str] = []
    motifs: dict[str, dict] = {}
    observations: dict[str, dict] = {}

    for type_doc, dossier, registre in (
        ("motif", "motifs", motifs),
        ("observation", "observations", observations),
    ):
        for chemin in sorted((racine / dossier).rglob("*.yaml")):
            rel = chemin.relative_to(racine)
            try:
                doc = charger(chemin)
            except yaml.YAMLError as e:
                erreurs.append(f"{rel} : YAML invalide ({e})")
                continue
            if not isinstance(doc, dict):
                erreurs.append(f"{rel} : le fichier doit contenir un objet")
                continue
            for err in schemas[type_doc].iter_errors(doc):
                lieu = "/".join(str(p) for p in err.absolute_path) or "(racine)"
                erreurs.append(f"{rel} : {lieu} : {err.message}")
            ident = doc.get("id")
            if ident and chemin.stem != ident:
                erreurs.append(f"{rel} : le fichier doit s'appeler {ident}.yaml")
            if ident in registre:
                erreurs.append(f"{rel} : id en double ({ident})")
            if ident:
                registre[ident] = doc
            for champ, texte in textes_libres(doc, type_doc):
                for nom, motif_re in IDENTIFIANTS.items():
                    if isinstance(texte, str) and motif_re.search(texte):
                        erreurs.append(
                            f"{rel} : {champ} contient un(e) {nom}. "
                            "Anonymise ou reconstitue l'exemple (voir CHARTE.md)."
                        )

    for ident, doc in motifs.items():
        for i, ex in enumerate(doc.get("exemples", [])):
            if "image" in ex and not (racine / ex["image"]).is_file():
                erreurs.append(f"motif {ident} : exemples[{i}].image introuvable ({ex['image']})")
        if not doc.get("sources") and doc.get("statut") != "propose":
            erreurs.append(f"motif {ident} : un motif sans source doit rester au statut 'propose'")
        for autre in doc.get("voir_aussi", []):
            if autre not in motifs:
                erreurs.append(f"motif {ident} : voir_aussi référence un motif inconnu ({autre})")
            if autre == ident:
                erreurs.append(f"motif {ident} : voir_aussi ne peut pas se référencer lui-même")

    for ident, doc in observations.items():
        for m in doc.get("motifs", []):
            if m not in motifs:
                erreurs.append(f"observation {ident} : motif inconnu ({m})")

    if erreurs:
        print(f"{len(erreurs)} erreur(s) :")
        for e in erreurs:
            print(f"  - {e}")
        return 1
    print(f"OK : {len(motifs)} motif(s), {len(observations)} observation(s) valides.")
    return 0


if __name__ == "__main__":
    sys.exit(main(Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()))
