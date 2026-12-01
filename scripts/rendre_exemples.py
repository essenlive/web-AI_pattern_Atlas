#!/usr/bin/env python3
"""Rend chaque maquette exemples/<id>.html en medias/<id>-01.webp (1200 px de large, hauteur recadrée sur le contenu, 750 px au plus).

Les maquettes sont des reconstitutions faites pour l'atlas : aucune ne reproduit
une production réelle. Usage : python scripts/rendre_exemples.py [id ...]
Nécessite playwright (pip) et un Chrome ou Chromium, plus ffmpeg pour le WebP.
"""
from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

RACINE = Path(__file__).resolve().parent.parent
SOURCES = RACINE / "exemples"
SORTIE = RACINE / "medias"


def main(ids: list[str]) -> int:
    pages = sorted(p for p in SOURCES.glob("*.html") if not p.name.startswith("_"))
    if ids:
        pages = [p for p in pages if p.stem in ids]
    SORTIE.mkdir(exist_ok=True)
    chrome = os.environ.get("CHROME") or next(
        (c for c in ("/usr/bin/google-chrome", "/usr/bin/chromium") if Path(c).exists()), None
    )
    with sync_playwright() as p:
        nav = p.chromium.launch(executable_path=chrome) if chrome else p.chromium.launch()
        page = nav.new_page(viewport={"width": 1200, "height": 750}, device_scale_factor=1)
        for src in pages:
            page.goto(src.as_uri())
            page.wait_for_load_state("networkidle")
            page.evaluate("document.fonts.ready")
            png = SORTIE / f"{src.stem}-01.png"
            # Recadre en hauteur sur le contenu (les maquettes de texte laissent du vide en bas).
            bas = page.evaluate("""() => Math.max(...[...document.body.querySelectorAll('*')]
                .map(e => e.getBoundingClientRect()).filter(r => r.height < 740).map(r => r.bottom))""")
            hauteur = int(min(750, max(420, bas + 36)))
            page.screenshot(path=str(png), clip={"x": 0, "y": 0, "width": 1200, "height": hauteur})
            webp = png.with_suffix(".webp")
            subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(png), "-quality", "82", str(webp)], check=True)
            png.unlink()
            # Provenance (facultatif) : inscrit l'origine dans l'image si Impeccable est disponible.
            impeccable = os.environ.get("IMPECCABLE")
            if impeccable:
                subprocess.run([impeccable, "embed-prompt", str(webp), "--prompt",
                    f"Origine : maquette reconstituée pour l'Atlas des motifs IA (exemples/{src.stem}.html), "
                    "rendue par scripts/rendre_exemples.py. Aucune production réelle, aucune image générée par IA."],
                    check=False, capture_output=True)
            print(f"{src.stem} -> {webp.relative_to(RACINE)}")
        nav.close()
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
