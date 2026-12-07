#!/usr/bin/env python3
"""Controleer dat elke verwijzing in CONSTRAINTS.md naar iets bestaands wijst.

Waarom dit bestaat. Nadat de metingen naar STATUS.md en de drempels naar
scripts/constraints.toml verhuisden, is CONSTRAINTS.md een document van
verwijzingen geworden. Een verwijzing naar een bestand dat niet meer bestaat, of
naar een sectie die hernoemd is, is precies dezelfde stille out-of-sync als het
getal dat niemand las -- alleen moeilijker te zien, want de tekst leest nog prima.

Deze poort toetst drie dingen:
  1. elk pad in backticks dat op een bestand in deze repo lijkt, bestaat;
  2. elke sectienaam die naast `constraints.toml` wordt genoemd, staat erin;
  3. een sleutel die naast een sectie wordt genoemd (`[taal] fail_drempel`) bestaat.

Wat hij NIET doet: controleren of de waarde klopt. Een drempel die iemand verkeerd
heeft gezet is een beslissing, geen verwijzingsfout.

Gebruik:  python3 scripts/constraints_refs.py [--quiet] [--json]
Exit 0 = alle verwijzingen leven, 1 = minstens één dood, 2 = kon niet lezen.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
DOEL = REPO / "CONSTRAINTS.md"
TOML = REPO / "scripts" / "constraints.toml"

# Paden die in de tekst mogen staan zonder dat ze in deze repo bestaan.
EXTERN_OK = re.compile(r"^(?:~|/|https?://|docs/blog/posts/<)")
# Een span met een slash is een pad. Een losse bestandsnaam is meestal illustratief
# ("`publicatie.py`", "`robots.txt`") en wordt alleen getoetst als hij in de repo-root
# thuishoort -- anders zou elk voorbeeld in de tekst een verplicht bestand worden.
Lijkt_pad = re.compile(r"^(?:[\w.\-]+/)+[\w.\-*<>]+$")
ROOT_BESTANDEN = {
    "README.md",
    "AGENTS.md",
    "CONSTRAINTS.md",
    "GLOSSARY.md",
    "requirements.txt",
    "mkdocs.yml",
    ".blog-poort.yaml",
    ".gitignore",
}
# Gegenereerd en gitignored: bestaat lokaal, nooit in een CI-checkout. Wie hier een
# eis van maakt, laat de build falen op iets dat per ontwerp niet meereist.
GEGENEREERD = {"STATUS.md"}
# Bewust niet-bestaande paden, met de reden. Een historische vermelding hoort in de
# verleden tijd in de tekst te staan ("stond hier tot ...") en is geen verwijzing.
UITZONDERINGEN = {
    "_includes/js/mermaid.min.js.map": "bestaat bewust niet meer; genoemd als herkomst van de enige "
    "gitleaks-treffer in de historie (2026-11-30), in de verleden tijd",
}


def lees_toml() -> dict:
    try:
        import tomllib

        return tomllib.loads(TOML.read_text(encoding="utf-8")) if TOML.is_file() else {}
    except Exception:
        return {}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Toets de verwijzingen in CONSTRAINTS.md.")
    ap.add_argument("--quiet", action="store_true", help="alleen fouten printen")
    ap.add_argument("--json", action="store_true", help="machineleesbare uitvoer")
    args = ap.parse_args(argv)

    try:
        tekst = DOEL.read_text(encoding="utf-8")
    except OSError as exc:
        print(f"kan {DOEL} niet lezen: {exc}", file=sys.stderr)
        return 2

    dode_paden: list[str] = []
    dode_secties: list[str] = []
    dode_sleutels: list[str] = []

    # 1. paden in backticks
    for span in re.findall(r"`([^`\n]+)`", tekst):
        s = span.strip()
        if not s or " " in s or EXTERN_OK.match(s):
            continue
        if s in UITZONDERINGEN:
            continue
        # Gegenereerd en gitignored: lokaal aanwezig, in CI niet. Niet eisen.
        if s in GEGENEREERD:
            continue
        # Lokale git-state (.git/hooks/...), geen repo-inhoud: nooit in een checkout.
        if s.startswith(".git/"):
            continue
        # MIME-types als `image/*` bevatten een slash maar zijn geen pad.
        if "/" in s and s.split("/")[-1] == "*":
            continue
        is_pad = bool(Lijkt_pad.match(s))
        is_root = s in ROOT_BESTANDEN
        if not (is_pad or is_root):
            continue
        if not (REPO / s).exists():
            dode_paden.append(s)

    # 2 en 3. secties en sleutels van constraints.toml
    toml = lees_toml()
    if TOML.is_file():
        # Elke vorm als "[taal]" of "`[taal]` fail_drempel" in de tekst.
        for m in re.finditer(r"\[([a-z_]+)\]`?\s*(?:`?(\w+)`?)?", tekst):
            sectie, sleutel = m.group(1), m.group(2)
            if sectie not in toml:
                dode_secties.append(sectie)
                continue
            if sleutel and isinstance(toml[sectie], dict) and sleutel not in toml[sectie]:
                dode_sleutels.append(f"[{sectie}] {sleutel}")

    fouten = (
        [f"pad bestaat niet: {p}" for p in sorted(set(dode_paden))]
        + [f"sectie bestaat niet in constraints.toml: [{s}]" for s in sorted(set(dode_secties))]
        + [f"sleutel bestaat niet: {s}" for s in sorted(set(dode_sleutels))]
    )

    if args.json:
        print(
            json.dumps(
                {
                    "status": "ok" if not fouten else "fout",
                    "fouten": fouten,
                    "gecontroleerd": str(DOEL.relative_to(REPO)),
                },
                indent=1,
                ensure_ascii=False,
            )
        )
    elif fouten:
        for f in fouten:
            print(f"FOUT: {f}")
        print(f"\n{len(fouten)} dode verwijzing(en) in CONSTRAINTS.md")
    elif not args.quiet:
        print("verwijzingen: alles leeft")

    return 0 if not fouten else 1


if __name__ == "__main__":
    raise SystemExit(main())
