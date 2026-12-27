# BALLADEKAT DRAFT

Tabel, statistik og runder for vores FPL Draft-liga. En enkel side uden byggetrin.

- `site/` er selve siden: `index.html`, `data.json` og et tegnet hoved til hvert hold i `icons/`.
- `scripts/update.mjs` henter nye runder fra FPL Draft og skriver `site/data.json`.
- `data/` er de gemte runder, så hver runde kun hentes én gang.
- `config/` har pointreglerne.
- `.github/workflows/side.yml` henter point hver time, mens der spilles kampe, og lægger siden på GitHub Pages.

Holdene har numrene 1 til 9 i stedet for deres FPL-numre, og ligaens nummer ligger som hemmeligheden `LEAGUE_ID` i GitHub. Så kan ingen slå folks navne op herfra.
- `art/` tegner hovederne og titlen.

## Opdater pointene

Det sker af sig selv. Vil du gøre det med det samme, så tryk på **Run workflow** under Actions, Opdater siden.

På egen computer kræver det Node 22 eller nyere:

    LEAGUE_ID=... node scripts/update.mjs   # hent nye runder
    node scripts/update.mjs --offline     # regn om uden at hente

## Se siden lokalt

    python3 -m http.server -d site

Åbn derefter http://localhost:8000.

## Tegn hoveder og titel igen

    cd art && python3 paaknae.py

Kør det script, der passer til holdet, eller `title.py` for titlen.
