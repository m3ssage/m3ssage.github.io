# Constraints

Last reviewed: 2026-12-07 by @eelco (metingen naar STATUS.md, drempels naar
`scripts/constraints.toml`; de regels zelf ongewijzigd)

## Waarom hier geen getallen meer staan

Dit bestand was twee dingen tegelijk: een **contract** (regels die gedrag sturen, alleen de eigenaar
wijzigt ze) en een **dashboard** (metingen met datums). Die hebben tegengestelde eisen. Een contract
hoort stabiel te zijn; een meting veroudert per definitie. Omdat het één beschermd bestand was,
moest de eigenaar elke verouderde meting met de hand goedkeuren — en dus verouderde het, en bleef het
ondertussen als waarheid staan. Bij de splitsing stond hier "52 posts" terwijl er 61 waren.

De regels: **een getal dat een poort gebruikt staat in `scripts/constraints.toml`, een meting staat in
`STATUS.md`, en dit bestand verwijst.** Een getal dat hier toch als losse waarde staat, is een getal
dat niemand leest — en dat is precies de vorm van out-of-sync die je niet ziet. Zo stond
`"drempel": 10` in `scripts/complexity-baseline.json` tot 2026-12-07: op 1 zetten veranderde de poort
niet, want `scoreboard.py` las die sleutel nooit.

Verwijzen is beter dan variabelen. Een `{{drempel}}` in de tekst moet gerenderd worden, en dan heb je
een template, een generator én een beschermd bestand — drie lagen voor één getal, met een nieuwe
plek waar het mis kan gaan. "De drempel in `scripts/constraints.toml`" is één regel en kan niet
uiteenlopen.

## Floor (altijd, blokkerend, draait al)

- Geen secrets in de source (tokens, API-keys, wachtwoorden, private keys): de hygiëne-poort dekt de
  gewijzigde bestanden vóór de push, de secret-scan in CI dekt daarna de hele tree (zie de poorttabel)
- Geen lokale home-paden in tekst, config of frontmatter
- Geen post zonder header-afbeelding, `<!-- more -->`-marker of geldige frontmatter
- Kop-afbeelding altijd met breedte-attribuut (`{ align=right width="<breedte>" loading=lazy }`):
  een vierkant 1024px-beeld zonder attribuut rendert paginabreed (poort `header_image`). De breedte
  staat in `scripts/constraints.toml` onder `[publicatie] beeldbreedte`
- Geen `date` met `+HHMM` in plaats van `+HH:MM` (harde buildfout in de blog-plugin)
- Geen suppressie-comments die een check in CI of in een poort uitzetten
- Geen Nederlandstalige post zonder Nederlands onderwerp: de site is Engelstalig, Nederlands mag
  alleen als de post primair over Nederland gaat (poort `taal`, rubriek `blog-taal`; de drempel
  staat in `scripts/constraints.toml` onder `[taal]`)
- Categorieën komen uit `categories_allowed` in `mkdocs.yml`, en categorieën en tags blijven Engels
  ook als de post Nederlands is (de `frontmatter`-poort controleert de categorielijst)
- Een post in het Nederlands draagt de categorie `Dutch`, een Engelse post niet: `Dutch` is een
  taallabel naast de onderwerpscategorieën, deterministisch getoetst op de taal van de body in de
  `categorie`-poort (`blog-axi`, net als het bronlabel `YouTube` bij de videolink)
- Van een Nederlandse post volgen **titel** en **description** de taal van de post; een Nederlandse
  titel gaat samen met een expliciete Engelse `slug:` in de frontmatter, zodat de URL niet verandert
  (gebruikersbesluit 2026-10-12). Bestandsnaam, categorieën en tags blijven Engels
- Geen gegenereerde of grote bestanden in git (`/site` en `.cache` staan in `.gitignore`)
- Een postpagina toont zijn kop-afbeelding: `selectolax` staat in `requirements.txt` gepind op een
  versie die dat doet. Versie 1.0.1 liet het `<img>` op elke postpagina verdwijnen en leverde een
  lege `<p></p>`; wie die pin verzet, toetst dat opnieuw. Bewijs na een deploy:
  `python3 tests/acceptance/publicatie.py --post docs/blog/posts/<post>.md` → exit 0, met de
  afbeelding zelf in de gerenderde pagina. (Het oude bewijs,
  `curl -s <post-url> | grep -c glightbox` ≥ 1, kon niet falen: `glightbox.min.css` staat in de
  `<head>` van elke pagina. Vervangen op 2026-10-22.)
- Een getal dat een poort gebruikt, wordt hier niet herhaald maar aangewezen: zie de tabel
  **Waar elk getal staat**
- Dit bestand wordt niet verzwakt om een wijziging groen te krijgen

## De poorten

Deze draaien al. Het aantal is geen eigenschap van het contract: komt er een poort bij, dan komt er
een rij bij.

| Poort | Commando | Dekt |
|-------|----------|------|
| Inhoud | `blog-axi --changed` (exit 1 = fouten, 3 = beslissing van de gebruiker nodig) | asset-paden, frontmatter/datum, bestandsnaam, header-afbeelding, more-marker, de semantische neutraliteitspoort, de categorie-audit en de taalregel |
| Hygiëne | `.git/hooks/pre-push` → `python3 ~/.hermes/scripts/publicatie_hygiene.py --quiet --dashes=off` | secrets en lokale home-paden |
| Secrets | CI-stap `Secret scan (gitleaks)` → `gitleaks dir . --redact`, sha256-gepind, binary in `/tmp` zodat de checkout schoon blijft | elke credential-vorm in de hele tree van de commit die publiceert; exit 1 stopt de deploy; de hygiëne-poort kijkt alleen naar de gewijzigde bestanden en alleen vóór de push |
| Complexiteit | CI-stap `Complexity scoreboard` → `python3 scripts/scoreboard.py --baseline scripts/complexity-baseline.json` | cyclomatic complexity per blok (radon), met de drempel uit `scripts/constraints.toml`; een blok in `scripts/complexity-baseline.json` mag niet boven zijn eigen gemeten waarde groeien |
| Build | `mkdocs build --strict` | 0 warnings en een geslaagde build; dit draait in CI **vóór** de deploy en is blokkerend |
| Publiceren | `mkdocs gh-deploy --force` ná de strict-stap | alleen een groene build komt op de site: faalt de strict-stap, dan stopt de CI-job en deployt er niets |
| Publicatie | `python3 tests/acceptance/publicatie.py` (exit 0/1/2) | de pagina die de lezer krijgt is deze post: titel in de `<h1>`, kop-afbeelding in de lightbox op de breedte uit `scripts/constraints.toml`, en elk beeld in de postinhoud laadt (200, `image/*`). Draait ná de deploy en bij site-onderhoud, en blokkeert de "klaar"-claim |
| Referenties | `python3 scripts/constraints_refs.py` | elk pad, elke sectienaam en elke sleutel die dit bestand noemt bestaat echt; exit 1 bij een dode verwijzing, zodat een verhuisd bestand geen stille breuk wordt |

De secret-scan kijkt naar de tree, niet naar de historie. De volledige historie is op 2026-11-30 één
keer gescand en gaf één treffer: `generic-api-key` in `_includes/js/mermaid.min.js.map`, een
geminifieerde source map die niet meer in de repo staat — een false positive. Daarom is er géén
baseline-bestand: een baseline op een bestand dat niemand meer aanraakt verbergt het volgende echte
finding. Een credential die ooit is gecommit en later verwijderd, staat nog wel in de historie; dat is
een rotatie- en geen poortvraag.

Em/en-dashes zijn schrijfstijl, geen fout: daarom `--dashes=off`.

## Afgedwongen met getallen

De drempels staan in `scripts/constraints.toml`; deze tabel zegt **welke regel** geldt en **wie** hem
afdwingt. Het getal zelf staat er niet: zie de laatste kolom.

| Dimensie | Regel | Gecontroleerd door | Loopt bij |
|----------|-------|--------------------|-----------|
| Build | 0 warnings en een geslaagde build | `mkdocs build --strict` | CI, vóór de deploy (blokkerend) |
| Publiceren | Alleen een groene build komt op de site | `mkdocs gh-deploy --force` na de strict-stap | CI |
| Publicatie | De pagina die de lezer krijgt is deze post: titel in de `<h1>`, kop-afbeelding in de lightbox op `[publicatie] beeldbreedte`, en elk beeld in de postinhoud laadt (200, `image/*`) | `python3 tests/acceptance/publicatie.py` (exit 0/1/2) | ná de deploy, en bij site-onderhoud (blokkeert de "klaar"-claim) |
| Secrets | Geen credential in de tree die publiceert; exit 1 stopt de deploy | `gitleaks dir . --redact` (sha256-gepind, binary in `/tmp`) | CI, direct na checkout, vóór de complexiteits- en de strict-stap (blokkerend) |
| Complexiteit | Elk blok onder `[complexity] max`, behalve de twee bekende blokken in `scripts/complexity-baseline.json` (`publicatie.py` `run` en `scenario_images_load`, met reden); een bekend blok dat groeit faalt ook | `python3 scripts/scoreboard.py --baseline scripts/complexity-baseline.json` (radon; exit 0/1/2) | CI, vóór de strict build (blokkerend) |
| Referenties | Elk pad, elke sectienaam en elke sleutel die dit bestand noemt bestaat echt | `python3 scripts/constraints_refs.py` (exit 0/1) | CI, vóór de strict build (blokkerend) |

Faalt de strict-stap, dan stopt de CI-job en draait `gh-deploy` niet meer: een gewaarschuwde build
publiceert dus niets. Lokaal is diezelfde build een waarschuwing en geen poort:

```
~/.venvs/blog/bin/mkdocs build --strict --site-dir ~/.hermes/cache/scratch/site-strict-$(date +%H%M%S)
```

(bouw buiten de repo, of naar de gitignorde `site/`). De poorten in deze tabel zijn de enige
blokkerende checks op deze host.

## Gemeten, nog niet afgedwongen

De **meting** staat in `STATUS.md` (gegenereerd, met tijdstempel). Wat hier blijft is de **norm**: de
richting die geldt zodra iemand de meting leest.

| Metriek | Vandaag | Richting |
|---------|---------|----------|
| Aantal posts | zie `STATUS.md` | mag groeien, niet krimpen |
| Duur strict build | zie `STATUS.md` | mag niet boven `[build] max_seconden` komen |
| Hygiëne-waarschuwingen (dash-stijl) | zie `STATUS.md` | stijl, geen drempel |
| Categorie-audit (`blog-axi categorie`) | zie `STATUS.md` | 0 fouten houden; een let-op-signaal is een keuze van de gebruiker (`.blog-poort.yaml`, met reden en datum) |
| SEO/GEO-crawl (`seo_geo_check.py`) | zie `STATUS.md` | 0 fails houden; een nieuwe fail is een regressie, ook als de benchmark daalt |
| Neutraliteitspoort | zie `STATUS.md` | 0 fouten houden; nieuwe let-op-signalen blijven een keuze van de gebruiker (`blog-axi keur-goed <post> --reden "..."` of de post aanpassen) |
| Taalregel (`blog-axi taal`) | zie `STATUS.md` | 0 fouten houden; een post over Nederland mag in het Engels blijven, maar dan staat er bewust een let-op-signaal |

## Waar elk getal staat

| Getal | Bron | Waarom daar |
|-------|------|-------------|
| Complexity-drempel en de `high`-grens | `scripts/constraints.toml` `[complexity]` | `scoreboard.py` leest hem daar; de hardcoded waarde is alleen fallback als het bestand onleesbaar is, met een let-op op stderr |
| Taaldrempel en de let-op-band | `scripts/constraints.toml` `[taal]` | nog niet door `blog-axi` gelezen (peildatum 2026-12-07): dit is de bedoelde waarde, niet de afgedwongen — dat verschil hoort zichtbaar te zijn |
| Breedte van de kop-afbeelding | `scripts/constraints.toml` `[publicatie]` | dezelfde waarde moet in de post staan; één bron, twee lezers |
| Grens op de bouwduur | `scripts/constraints.toml` `[build]` | een build die er ver overheen gaat betekent dat er iets structureel mis is |
| Versie van `selectolax` en de andere dependencies | `requirements.txt` | dat bestand leest pip; een tweede kopie kan alleen achterlopen |
| Versie en sha256 van `gitleaks` | de CI-workflow | daar wordt hij gedownload en geverifieerd; een tweede kopie zegt niets over wat er draait |
| Toegestane categorieën | `mkdocs.yml` `categories_allowed` | de build leest het; de poort toetst ertegen |
| Complexity-uitzonderingen met reden en gemeten waarde | `scripts/complexity-baseline.json` | de uitzondering hoort naast de meting die hem rechtvaardigt |
| Alle metingen: postaantal, bouwduur, hygiëne-bevindingen, complexity-stand, SEO-uitkomsten, aantal let-op-signalen | `STATUS.md` | gegenereerd door `scripts/constraints_status.py`, met een tijdstempel; het is een foto, geen norm |

## Wat een meting niet mag worden

De verleiding na deze splitsing is om `STATUS.md` in CI te controleren en de build te laten falen als
een getal "verslechtert". Doe dat alleen voor getallen die een **regel** zijn, en zet die regel dan in
`constraints.toml`. Een meting die een drempel wordt, is een drempel die niemand heeft gekozen — en
dan geldt weer het oude probleem, maar nu met een generator ertussen.

## Uitzonderingen

| ID | Regel | Pad | Reden | Eigenaar | Verloopt |
|----|-------|-----|-------|----------|----------|
| | | | nog geen | | |
