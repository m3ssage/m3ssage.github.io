# Status

Gemeten op **2026-12-07 07:16** (CET).

Dit bestand wordt **gegenereerd** door `scripts/constraints_status.py`. Het bevat metingen, geen
regels: elke drempel staat in `scripts/constraints.toml` en elke regel in `CONSTRAINTS.md`. Wie
hier iets met de hand aanpast, verliest het bij de volgende run.

## Gemeten

| Metriek | Waarde |
|---------|--------|
| Markdown-bestanden in `docs/blog/posts` | 61 (61 met een datum in de naam) |
| Cyclomatic complexity | hoogste 12 (tests/acceptance/publicatie.py:344 run), 32 blokken, 2 boven de drempel 10 (exit 0) |
| Hygiëne (secrets, home-paden) | 0 bevindingen |
| Strict build | niet gemeten (draai met `--build`) |

## Gepinde versies (bron: `requirements.txt`)

- `mkdocs==1.6.1`
- `mkdocs-material==9.7.7`
- `mkdocs-nav-weight==0.3.0`
- `mkdocs-redirects==1.2.3`
- `mkdocs-glightbox==0.5.2`
- `selectolax==1.0.0`

## Drempels (bron: `scripts/constraints.toml`)

- **complexity** — max = 10.0, high = 20.0
- **taal** — fail_drempel = 0.049, letop_vanaf = 0.05, letop_tot = 0.3
- **publicatie** — beeldbreedte = 250
- **build** — max_seconden = 60

## Niet in deze run gemeten

De semantische poorten kosten een LLM-call per post en horen niet in een generator die je even
draait. Ze staan met hun commando in `CONSTRAINTS.md`:

- categorie-audit — `blog-axi categorie`
- taalregel — `blog-axi taal`
- neutraliteitspoort — `blog-axi --changed`
- SEO/GEO-crawl — `python3 scripts/seo_geo_check.py` (indien aanwezig)
