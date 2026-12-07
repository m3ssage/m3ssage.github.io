#!/usr/bin/env python3
"""Schrijf STATUS.md: de gemeten stand van deze repo, met een tijdstempel.

Waarom dit bestaat. CONSTRAINTS.md was twee documenten in één: een contract (regels
die gedrag sturen, alleen de eigenaar wijzigt ze) en een dashboard (metingen met
datums, verouderen per definitie). Omdat het één beschermd bestand was, moest de
eigenaar elke verouderde meting met de hand goedkeuren -- en dus verouderde het, en
bleef het ondertussen als waarheid staan.

De splitsing: CONSTRAINTS.md houdt de regels en verwijst voor elk getal naar de bron
(scripts/constraints.toml voor drempels, dit bestand voor metingen). Niets in
STATUS.md is een norm. Het is een foto, en de datum staat erbij zodat je kunt zien
hoe oud hij is.

Wat hier NIET in komt: de semantische poorten (categorie-audit, taalregel,
neutraliteit). Die kosten een LLM-call per post en horen niet in een generator die
je even draait. Ze staan in CONSTRAINTS.md als poort met hun commando.

Gebruik:
    python3 scripts/constraints_status.py            # schrijf STATUS.md
    python3 scripts/constraints_status.py --print    # alleen tonen
    python3 scripts/constraints_status.py --check    # exit 1 als STATUS.md afwijkt
    python3 scripts/constraints_status.py --build    # ook de buildtijd meten (traag)

Exit 0 = geschreven (of gelijk), 1 = --check vond een verschil, 2 = meting mislukte.
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

REPO = Path(__file__).resolve().parent.parent
STATUS = REPO / "STATUS.md"
CONSTRAINTS_TOML = REPO / "scripts" / "constraints.toml"
TZ = ZoneInfo("Europe/Amsterdam")


def sh(cmd: list[str], cwd: Path = REPO) -> tuple[int, str]:
    try:
        r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=600)
        return r.returncode, (r.stdout or "") + (r.stderr or "")
    except (OSError, subprocess.TimeoutExpired) as exc:
        return 127, str(exc)


def tel_posts() -> tuple[int, int]:
    """(markdown-bestanden in docs/blog/posts, waarvan met een datum in de naam)."""
    map_ = REPO / "docs" / "blog" / "posts"
    if not map_.is_dir():
        return 0, 0
    alle = sorted(map_.glob("*.md"))
    gedateerd = [p for p in alle if re.match(r"\d{4}-\d{2}-\d{2}", p.name)]
    return len(alle), len(gedateerd)


def lees_drempels() -> dict:
    try:
        import tomllib

        return tomllib.loads(CONSTRAINTS_TOML.read_text(encoding="utf-8"))
    except Exception:
        return {}


def complexity() -> tuple[str, str]:
    """(samenvatting, exit-uitleg) uit scoreboard.py --json."""
    rc, out = sh(
        [
            sys.executable,
            "scripts/scoreboard.py",
            "--json",
            "--baseline",
            "scripts/complexity-baseline.json",
        ]
    )
    begin = out.find("{")
    if begin < 0:
        return "kon niet meten", out.strip()[:120]
    try:
        d = json.loads(out[begin:])
    except json.JSONDecodeError:
        return "kon niet meten", "ongeldige JSON"
    # De JSON geeft `blocks` als AANTAL, niet als lijst; de hoogste waarde zit in
    # `max` met zijn pad in `max_at`. Lees wat er staat in plaats van te gokken.
    drempel = d.get("threshold")
    hoogste = d.get("max")
    waar = d.get("max_at") or "?"
    over = d.get("over_threshold")
    n = d.get("blocks")
    tekst = f"hoogste {hoogste:g} ({waar}), {n} blokken, {over} boven de drempel {drempel:g}"
    return tekst, f"exit {rc}"


def hygiene() -> str:
    script = Path.home() / ".hermes" / "scripts" / "publicatie_hygiene.py"
    if not script.is_file():
        return "script niet gevonden"
    rc, out = sh([sys.executable, str(script), "--quiet", "--dashes=off"])
    regels = [r for r in out.splitlines() if r.strip()]
    if rc == 0 and not regels:
        return "0 bevindingen"
    return f"{len(regels)} bevinding(en), exit {rc}"


def build_tijd() -> str:
    """De strict build, getimed. Buiten de repo zodat er niets in de tree belandt."""
    site = Path.home() / ".hermes" / "cache" / "scratch" / f"status-build-{int(time.time())}"
    mkdocs = Path.home() / ".venvs" / "blog" / "bin" / "mkdocs"
    cmd = [str(mkdocs) if mkdocs.is_file() else "mkdocs"]
    t0 = time.monotonic()
    rc, out = sh(cmd + ["build", "--strict", "--site-dir", str(site)])
    duur = time.monotonic() - t0
    where = "geslaagd" if rc == 0 else f"exit {rc}"
    warns = len(re.findall(r"(?i)warning", out))
    return f"{duur:.1f} s, {where}, {warns} waarschuwing(en)"


def versies() -> list[str]:
    """De pins die een regel in CONSTRAINTS.md dragen; requirements.txt is de bron."""
    req = REPO / "requirements.txt"
    if not req.is_file():
        return []
    uit = []
    for regel in req.read_text(encoding="utf-8").splitlines():
        regel = regel.strip()
        if not regel or regel.startswith("#"):
            continue
        if re.match(r"^(selectolax|mkdocs-material|mkdocs)\b", regel, re.I):
            uit.append(regel)
    return uit


def bouw(with_build: bool) -> tuple[str, bool]:
    drempels = lees_drempels()
    nu = datetime.now(TZ)
    total, gedateerd = tel_posts()
    cplx, cplx_exit = complexity()

    L = [
        "# Status",
        "",
        f"Gemeten op **{nu:%Y-%m-%d %H:%M}** ({nu.tzname()}).",
        "",
        "Dit bestand wordt **gegenereerd** door `scripts/constraints_status.py`. Het bevat metingen, geen",
        "regels: elke drempel staat in `scripts/constraints.toml` en elke regel in `CONSTRAINTS.md`. Wie",
        "hier iets met de hand aanpast, verliest het bij de volgende run.",
        "",
        "## Gemeten",
        "",
        "| Metriek | Waarde |",
        "|---------|--------|",
        f"| Markdown-bestanden in `docs/blog/posts` | {total} ({gedateerd} met een datum in de naam) |",
        f"| Cyclomatic complexity | {cplx} ({cplx_exit}) |",
        f"| Hygiëne (secrets, home-paden) | {hygiene()} |",
    ]
    if with_build:
        L.append(f"| Strict build | {build_tijd()} |")
    else:
        L.append("| Strict build | niet gemeten (draai met `--build`) |")

    v = versies()
    if v:
        L += ["", "## Gepinde versies (bron: `requirements.txt`)", ""]
        L += [f"- `{x}`" for x in v]

    if drempels:
        L += ["", "## Drempels (bron: `scripts/constraints.toml`)", ""]
        for sectie, waarden in drempels.items():
            if not isinstance(waarden, dict):
                continue
            paren = ", ".join(f"{k} = {val}" for k, val in waarden.items())
            L.append(f"- **{sectie}** — {paren}")

    L += [
        "",
        "## Niet in deze run gemeten",
        "",
        "De semantische poorten kosten een LLM-call per post en horen niet in een generator die je even",
        "draait. Ze staan met hun commando in `CONSTRAINTS.md`:",
        "",
        "- categorie-audit — `blog-axi categorie`",
        "- taalregel — `blog-axi taal`",
        "- neutraliteitspoort — `blog-axi --changed`",
        "- SEO/GEO-crawl — `python3 scripts/seo_geo_check.py` (indien aanwezig)",
        "",
    ]
    return "\n".join(L), True


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Genereer STATUS.md met de gemeten stand.")
    ap.add_argument("--check", action="store_true", help="exit 1 als STATUS.md afwijkt van een verse meting")
    ap.add_argument("--print", dest="toon", action="store_true", help="alleen tonen, niet schrijven")
    ap.add_argument("--build", action="store_true", help="ook de strict build meten (traag)")
    args = ap.parse_args(argv)

    tekst, ok = bouw(args.build)
    if not ok:
        print("meting mislukt", file=sys.stderr)
        return 2

    if args.toon:
        print(tekst)
        return 0

    bestaand = STATUS.read_text(encoding="utf-8") if STATUS.is_file() else ""
    if args.check:
        # Alleen de regel met de meetdatum negeren: de rest moet kloppen. Anders
        # faalt de check altijd, want de tijdstempel is per definitie anders.
        zonder = lambda t: "\n".join(r for r in t.splitlines() if not r.startswith("Gemeten op **"))
        if zonder(bestaand) != zonder(tekst):
            print("STATUS.md wijkt af van een verse meting; draai het script zonder --check")
            return 1
        print("STATUS.md is actueel")
        return 0

    STATUS.write_text(tekst, encoding="utf-8")
    print(f"STATUS.md geschreven ({len(tekst)} tekens)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
