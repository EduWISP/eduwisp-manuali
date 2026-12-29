#!/usr/bin/env python3
# SPDX-License-Identifier: CC-BY-SA-4.0
# Copyright (C) 2026 Michele Salerno e i contributori di EduWISP
"""Compone guide rapide e manuali in Markdown, pronti per pandoc.

Uso: componi.py CARTELLA_DOCS CARTELLA_USCITA
Le guide rapide sono in guide/<lingua>/. I manuali mettono in testa la guida rapida e poi le
pagine del sito (repository docs) elencate in manuali/elenco.json: così restano allineati.
"""

import json
import re
import sys
from pathlib import Path

QUI = Path(__file__).resolve().parent
TESTATA = re.compile(r"\A---\n.*?\n---\n", re.S)
IMMAGINE = re.compile(r"\{\{\s*'(/assets/[^']+)'\s*\|\s*relative_url\s*\}\}")
LIQUID = re.compile(r"\{%.*?%\}|\{\{.*?\}\}", re.S)
NUMERO_TITOLO = re.compile(r"^(#{1,6} )\d+\. ", re.M)
LINK_MD = re.compile(r"\[([^\]]+)\]\((?!https?://|#)[^)]*\)")


def pagina(docs: Path, rel: str) -> str:
    testo = TESTATA.sub("", (docs / "docs" / rel).read_text(encoding="utf-8"))
    testo = IMMAGINE.sub(lambda m: str(docs / "docs" / m.group(1).lstrip("/")), testo)
    testo = LIQUID.sub("", testo)
    testo = LINK_MD.sub(r"\1", testo)
    # Nel manuale ogni pagina del sito è un capitolo (il suo titolo «#»).
    return testo.strip() + "\n"


def guida(lingua, nome) -> str:
    testo = (QUI / "guide" / lingua / f"{nome}.md").read_text(encoding="utf-8")
    return testo.replace("](../../img/", f"]({QUI}/img/")


def main(docs, uscita):
    docs, uscita = Path(docs).resolve(), Path(uscita)
    elenco = json.loads((QUI / "manuali" / "elenco.json").read_text(encoding="utf-8"))
    for lingua, manuali in elenco.items():
        if lingua.startswith("_"):
            continue
        cartella = uscita / lingua
        cartella.mkdir(parents=True, exist_ok=True)
        for nome, m in manuali.items():
            g = guida(lingua, m["guida"])
            (cartella / f"guida-rapida-{nome}.md").write_text(g, encoding="utf-8")
            corpo = TESTATA.sub("", g)
            premessa = QUI / "premessa" / lingua / f"{nome}.md"
            testa = [premessa.read_text(encoding="utf-8")] if premessa.exists() else []
            parti = testa + [corpo] + [pagina(docs, p) for p in m["pagine"]]
            # Nel manuale numera pandoc: via i numeri scritti a mano nei titoli.
            parti = [NUMERO_TITOLO.sub(r"\1", x) for x in parti]
            testata = (
                f"---\ntitle: \"{m['titolo']}\"\nsubtitle: EduWISP\nlang: {lingua}\n"
                f"toc-title: {'Indice' if lingua == 'it' else 'Contents'}\n---\n\n"
            )
            (cartella / f"manuale-{nome}.md").write_text(
                testata + "\n\n".join(parti), encoding="utf-8"
            )


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(*sys.argv[1:])
