# Constraints

Last reviewed: 2026-11-30 by @eelco (secret-scan als vierde poort toegevoegd, op zijn opdracht)

## Floor (altijd, blokkerend, draait al)

- Geen secrets in de source (tokens, API-keys, wachtwoorden, private keys): de hygiëne-poort dekt de
  gewijzigde bestanden vóór de push, de secret-scan in CI dekt daarna de hele tree (zie de poorttabel)
- Geen lokale home-paden in tekst, config of frontmatter
- Geen post zonder header-afbeelding, `<!-- more -->`-marker of geldige frontmatter
- Kop-afbeelding altijd met breedte-attribuut (`{ align=right width="250" loading=lazy }`): een
  vierkant 1024px-beeld zonder attribuut rendert paginabreed (poort `header_image`, sinds v0.7.1)
- Geen `date` met `+HHMM` in plaats van `+HH:MM` (harde buildfout in de blog-plugin)
- Geen suppressie-comments die een check in CI of in een poort uitzetten
- Geen Nederlandstalige post zonder Nederlands onderwerp: de site is Engelstalig, Nederlands mag
  alleen als de post primair over Nederland gaat (poort `taal`, rubriek `blog-taal`)
- Categorieën komen uit `categories_allowed` in `mkdocs.yml`, en categorieën en tags blijven Engels
  ook als de post Nederlands is (de `frontmatter`-poort controleert de categorielijst)
- Een post in het Nederlands draagt de categorie `Dutch`, een Engelse post niet: `Dutch` is een
  taallabel naast de onderwerpscategorieën, deterministisch getoetst op de taal van de body in de
  `categorie`-poort (`blog-axi`, net als het bronlabel `YouTube` bij de videolink)
- Van een Nederlandse post volgen **titel** en **description** de taal van de post; een Nederlandse
  titel gaat samen met een expliciete Engelse `slug:` in de frontmatter, zodat de URL niet verandert
  (gebruikersbesluit 2026-10-12). Bestandsnaam, categorieën en tags blijven Engels
- Geen gegenereerde of grote bestanden in git (`/site` en `.cache` staan in `.gitignore`)
- Een postpagina toont zijn kop-afbeelding: de dependencies in `requirements.txt` zijn gepind op
  versies die dat doen (`selectolax==1.0.0`; 1.0.1 laat het `<img>` op elke postpagina verdwijnen en
  levert een lege `<p></p>`). Bewijs na een deploy: `python3 tests/acceptance/publicatie.py --post
  docs/blog/posts/<post>.md` → exit 0, met de afbeelding zelf in de gerenderde pagina. (Het oude bewijs,
  `curl -s <post-url> | grep -c glightbox` ≥ 1, kon niet falen: `glightbox.min.css` staat in de `<head>`
  van elke pagina, dus die regel gaf altijd ≥ 1. Vervangen op 2026-10-22.)
- Dit bestand wordt niet verzwakt om een wijziging groen te krijgen

Deze floor wordt al afgedwongen door twee poorten die vóór de push draaien, plus één metrics-poort in CI:

| Poort | Commando | Dekt |
|-------|----------|------|
| Inhoud | `blog-axi --changed` (exit 1 = fouten, 3 = beslissing van de gebruiker nodig) | asset-paden, frontmatter/datum, bestandsnaam, header-afbeelding, more-marker, de semantische neutraliteitspoort, de categorie-audit en de taalregel |
| Hygiëne | `.git/hooks/pre-push` → `python3 ~/.hermes/scripts/publicatie_hygiene.py --quiet --dashes=off` | secrets en lokale home-paden |
| Secrets | CI-stap `Secret scan (gitleaks)` → `gitleaks dir . --redact` (v8.30.1, sha256-gepind, binary in `/tmp` zodat de checkout schoon blijft) | elke credential-vorm in de hele tree van de commit die publiceert (gitleaks' eigen regelset, plus `.env`/`*.pem`/`*.key` op bestandsnaam); de hygiëne-poort kijkt alleen naar de gewijzigde bestanden en alleen vóór de push |
| Complexiteit | CI-stap `Complexity scoreboard` → `python3 scripts/scoreboard.py --baseline scripts/complexity-baseline.json` | cyclomatic complexity per blok (radon): boven 10 faalt, tenzij de uitzondering met reden en gemeten waarde in `scripts/complexity-baseline.json` staat — een bekend blok mag niet boven zijn eigen waarde groeien |

De secret-scan kijkt naar de tree, niet naar de historie: de volledige historie (353 commits) is op
2026-11-30 één keer gescand en gaf één treffer, `generic-api-key` in `_includes/js/mermaid.min.js.map`
(een geminifieerde source map die niet meer in de repo staat) — een false positive. Daarom is er géén
baseline-bestand: een baseline op een bestand dat niemand meer aanraakt verbergt het volgende echte
finding. Een credential die ooit is gecommit en later verwijderd, staat nog wel in de historie; dat is
een rotatie- en geen poortvraag.

Em/en-dashes zijn schrijfstijl, geen fout: daarom `--dashes=off` (gemeten 2026-10-07: 349 in `docs/`).

## Afgedwongen met getallen

| Dimensie | Regel | Gecontroleerd door | Loopt bij |
|----------|-------|--------------------|-----------|
| Build | 0 warnings en een geslaagde build | `mkdocs build --strict` | CI, vóór de deploy (blokkerend) |
| Publiceren | Alleen een groene build komt op de site | `mkdocs gh-deploy --force` na de strict-stap | CI |
| Publicatie | De pagina die de lezer krijgt is deze post: titel in de `<h1>`, kop-afbeelding op `width="250"` in de lightbox, en elk beeld in de postinhoud laadt (200, `image/*`) | `python3 tests/acceptance/publicatie.py` (exit 0/1/2) | ná de deploy, en bij site-onderhoud (blokkeert de "klaar"-claim) |
| Secrets | Geen credential in de tree die publiceert; exit 1 stopt de deploy | `gitleaks dir . --redact` (v8.30.1, sha256-gepind) | CI, direct na checkout, vóór de complexiteits- en de strict-stap (blokkerend) |
| Complexiteit | Elk blok onder cyclomatic complexity 10, behalve de twee bekende blokken in `scripts/complexity-baseline.json` (`publicatie.py` `run` 12 en `scenario_images_load` 11, met reden); een bekend blok dat groeit faalt ook | `python3 scripts/scoreboard.py --baseline scripts/complexity-baseline.json` (radon; exit 0/1/2) | CI, vóór de strict build (blokkerend) |

Faalt de strict-stap, dan stopt de CI-job en draait `gh-deploy` niet meer: een gewaarschuwde build
publiceert dus niets. Lokaal is diezelfde build een waarschuwing en geen poort:
`~/.venvs/blog/bin/mkdocs build --strict --site-dir ~/.hermes/cache/scratch/site-strict-$(date +%H%M%S)`
(bouw buiten de repo, of naar de gitignorde `site/`). De vier poorten hierboven (twee vóór de push, de
complexiteits- en de secret-scan in CI) blijven de enige blokkerende checks op deze host.

## Gemeten, nog niet afgedwongen

| Metriek | Vandaag | Richting |
|---------|---------|----------|
| Aantal posts | 52 | mag groeien, niet krimpen |
| Duur strict build | 8 s (6,5 s build) | mag niet boven ~60 s komen |
| Hygiëne-waarschuwingen (dash-stijl) | 48 over 67 bestanden | stijl, geen drempel |
| Categorie-audit (`blog-axi categorie`) | 0 fouten, 24 let-op-signalen over 52 posts (gemeten 2026-10-12, met het 13e label `Dutch` en de fail-drempel op **0,049**) | 0 fouten houden; de 0,05–0,30-band en de twee `bronlabel_ontbreekt`-gevallen blijven geaccepteerde keuzes |
| SEO/GEO-crawl (loop 006, `seo_geo_check.py`) | 0 fails (0 site, 0 pagina), benchmark 27/28 — 2026-10-10, ronde 2 (50 post-descriptions + `llms.txt`) | 0 fails houden; volgende notes: JSON-LD, `og:type=article`, de "Index"-titels van lijstpagina's |
| SEO/GEO-crawl, ronde 1 | 0 site-fails, 50 pagina-fails (posts deelden de site-description), benchmark 27/28 — 2026-10-10 (`6fd6a0e`) | — |
| SEO/GEO-crawl, nulmeting | 1 site-fail (`robots.txt` 404), 85 pagina-fails (generator-default), benchmark 27/28 — 2026-10-10 | — |
| Neutraliteitspoort | 2× let-op, 0 fouten (`2025-07-19-184.md`, `2025-07-28-276.md`), beide **goedgekeurd door de gebruiker op 2026-10-10** (`.blog-poort.yaml`) — gemeten over alle 50 posts | nieuwe let-op-signalen blijven een keuze van de gebruiker: `blog-axi keur-goed <post> --reden "..."` of de post aanpassen |
| Taalregel (`blog-axi taal`) | 0 fouten, 3 let-op-signalen; 10 van de 52 posts gaan over Nederland en die 10 staan in het Nederlands (gemeten 2026-10-12 na de vertaalronde, ≈$0,005) | 0 fouten houden; een post over Nederland mag in het Engels blijven, maar dan staat er bewust een let-op-signaal |

## Uitzonderingen

| ID | Regel | Pad | Reden | Eigenaar | Verloopt |
|----|-------|-----|-------|----------|----------|
| | | | nog geen | | |
