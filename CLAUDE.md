# Trainingssite "Op weg naar Hoorn"

Statische GitHub Pages-site (branch `main`, root) met een 30-weken trainingsschema richting IRONMAN 70.3 Westfriesland (Hoorn, zo 20 juni 2027).

Na Hoorn: **marathon van Oslo, za 18 september 2027** (start 09:00, limiet 6 uur, halverwege binnen 3 uur). Doel: ontspannen uitlopen (±4u45–5u15). In `generate.py` (lijst `M`) staan weken 31–43: 2 herstelweken, 9 weken marathonopbouw (3:1, lange duurloop op zondag tot ±3 uur in week 40), 2 weken taper, raceweek 43 (marathon op zaterdag). Op haar verzoek loopt ze dan 3× per week, met een aangepaste weekindeling na Hoorn: ma zwemles+kracht A, di Tacx rustig, wo kwaliteitsloop, do rust, vr zwemmen rustig+kracht B, **za korte rustige loop** (in plaats van fietsen), zo lange duurloop. Marathontempo wordt vastgesteld na de halve marathon van Alphen.

Tussendoel: **20 van Alphen, halve marathon**, gepland op zo 7 maart 2027 (week 15). Week 15 is een raceweek (lichter), week 16 een herstelweek, week 17 weer opbouw. Dit is een B-race: goed lopen, maar het hoofddoel blijft Hoorn.

Vaste afspraak: **elke maandag om 21:00 zwemles**. Dat is haar maandagse zwemtraining (in `generate.py` vanaf 7 dec 2026 als "Zwemles"): beoordeel die op rustig en ontspannen zwemmen, niet op afstand of tempo. De avondupdate (19:00) ziet het maandagzwemmen dus nog niet: schrijf op maandagavond niet dat het zwemmen nog niet gedaan is, maar dat de zwemles vanavond nog komt. De ochtendupdate van dinsdag logt de zwemles bij maandag.

**Extra zwemmen (op haar verzoek, vanaf week 6 / 28 dec 2026):** 1× per week (ma–zo) een extra zwembeurt op een dag die ze zelf kiest. In `generate.py` staat dat als weekregel (`extra`), niet als sessie op een vaste dag. Beoordeling in het logboek:
- De eerste extra zwembeurt van de week is onderdeel van het plan: log hem als `"Zwembad (extra, eigen keuze) · …"` en geef `goed` als hij rustig was (gem. hartslag zoals haar gewone rustige zwemmen, ±115–130) en niet te lang (normaal 30–45 min, herstelweek/taper/raceweek Alphen ≤30 min). Dat geldt ook op donderdag (rustdag) of naast een andere training op dezelfde dag: dan niet als `aandacht` aanmerken.
- Langer of duidelijk harder dan dat, of een tweede (of derde) extra zwembeurt in dezelfde week: `aandacht`.
- In de raceweken van Hoorn (week 30) en Oslo (week 43) is er geen extra zwembeurt.
- Geen extra zwembeurt gedaan: niets loggen, nooit `gemist` (het is vrijwillig).

Reizen (op haar verzoek herstelweken): **8–14 feb 2027 UK** (week 12, eigen indeling via `aanpassingen.json`: ma Tacx, di kracht, wo rust, do lopen, vr zwem+kracht, za duurrit, zo duurloop+zwemmen; geen zwemles) en **26 apr–2 mei 2027 US** (week 23, gewone indeling maar korter; geen zwemles). Om het ritme te houden is de herstelweek van week 13 naar 12 verschoven en die van week 25 naar 23. Kerst: do 24 dec zwemmen+kracht, vr 25 dec rust.

## Bestanden
- `index.html`: de site (vanilla HTML/JS, leest `data.js`).
- `data.js`: **gegenereerd**, niet met de hand aanpassen.
- `tools/generate.py`: het schema (weekopzet, sessies, kracht A/B). Schrijft `data.js`.
- `tools/aanpassingen.json`: aanpassingen op het schema per datum (zie hieronder). Hiermee worden trainingen getweakt zonder `generate.py` te wijzigen.
- `tools/logboek.json`: per datum (`YYYY-MM-DD`) wat er gedaan is plus feedback. Dit is het bestand dat de dagelijkse update bijwerkt.

Na elke wijziging: `python3 tools/generate.py`, commit en push naar `main`.

## Logboek-formaat
```json
"2026-11-19": {
  "gedaan": [{"sport": "fietsen", "tekst": "62 min · 19,2 km/u · hartslag gem. 146"}],
  "oordeel": "goed | aandacht | gemist | advies",
  "feedback": "Korte coachfeedback in de je-vorm."
}
```
- `sport`: zwemmen, fietsen, lopen, kracht, of iets anders.
- `goed` = volgens plan / juiste intensiteit. `aandacht` = gedaan, maar te hard, te lang of op een rustdag. `gemist` = geplande training niet gedaan (geen `gedaan`-items). `advies` = advies op basis van readiness/HRV/slaap/hersteltijd (geen `gedaan`-items nodig). De avondupdate (19:00) zet advies voor morgen, de ochtendupdate (05:00) zet of controleert advies voor vandaag met de verse nachtdata. Zodra er voor die dag activiteiten zijn, of de dag voorbij is, wordt de advies-entry vervangen door de gewone entry (goed/aandacht/gemist).
- Eén entry per datum. Bestaat de datum al, vul dan aan (niet dubbel).

## Trainingen aanpassen
De coach (Claude) mag en moet het schema bijsturen als de data daarom vraagt. Kleine of tijdelijke aanpassingen gaan via `tools/aanpassingen.json`. Die vervangen de sessies van één dag volledig:
```json
"2026-11-24": {
  "reden": "Korte uitleg in de je-vorm, zichtbaar op de site",
  "sessies": [
    {"sport": "fietsen", "title": "Tacx rustig", "min": 45, "detail": "45 min rustig, cadans 85–95.", "zone": "Z1–Z2", "key": false},
    {"ref": "krachtA", "fase": "basis1", "soort": "herstel"},
    {"ref": "rust", "detail": "Volledige rust."}
  ]
}
```
`ref` kan `krachtA`, `krachtB` of `rust` zijn (`fase`: reset/basis1/basis2/opbouw/specifiek/taper, `soort`: opbouw/herstel).

Wanneer aanpassen (richtlijnen):
- Readiness < 25 of hersteltijd > 48 u op een ★-dag: ★-training van vandaag/morgen omzetten naar rustig of rust.
- 2+ keer achter elkaar te hard op rustige trainingen: komende rustige sessies korter maken en de hartslaggrens herhalen.
- Gemiste trainingen: niet inhalen. Bij 3+ gemiste trainingen in een week: de volgende week ~15% lichter maken.
- Signalen van overbelasting (meerdere dagen lage readiness/HRV onder baseline, pijn): volume verlagen of een herstelweek naar voren halen.
- Gaat het structureel makkelijker dan gepland (zones goed, readiness hoog): lichte verzwaring mag (max ~10% per week).
- Testresultaten (week 2 zwemtest, week 9 tests, halve marathon Alphen = looptest, week 16 zwemtest, week 17 fietstest): zones/tempo's in teksten, `CLAUDE.md` en `index.html` bijwerken.
- Structurele wijzigingen voor meerdere weken mogen in `tools/generate.py`, maar alleen met duidelijke reden in commit en samenvatting aan Yannick.
- De racedata (Hoorn 20 juni, Oslo 18 sep), de weekindeling (t/m Hoorn: ma zwem+kracht, di fiets, wo lopen, do rust, vr zwem+kracht, za fiets, zo lopen; na Hoorn za korte loop in plaats van fietsen) en het verleden (data vóór vandaag) niet wijzigen.
- Na de halve marathon van Alphen: ook het marathontempo (`MT` in `generate.py`) en de verwachte finishtijd voor Oslo bijwerken.

## Schrijfstijl
- Vraag de atleet nooit om iets door te sturen: alle data komt uit Garmin Moeder.
- Nederlands, spreek de atleet aan met **je**. Kort: 1–3 zinnen. Eerlijk maar bemoedigend.
- Noem concrete cijfers (afstand, tijd, tempo, gem. hartslag).
- Geen volledige naam, geen medische claims.

## Zones (hartslag)
| | Lopen | Fietsen |
|---|---|---|
| Z1 | < 135 | < 120 |
| Z2 | 135–150 | 120–140 |
| Z3 | 151–160 | 141–152 |
| Z4 | 161–172 | 153–166 |
| Z5 | > 172 | > 166 |

Zwemmen (zwemtest 11 dec 2026: 1000 m in 36:08 zwemtijd = ±3:37/100 m): rustig ±4:00/100 m, duur/gelijkmatig ±3:50, stevig/tempo ±3:35–3:40, raceduur ±3:45–3:50. Vanaf week 4 rekent `generate.py` met ±4:06/100 m inclusief pauzes. Bij Garmin Training Readiness < 25 of hersteltijd > 48 u: ★-training vervangen door rustig of rust.

## Garmin
Alleen de connector **Garmin Moeder** (`garmin-moeder` tools) gebruiken. De connector **Garmin** (zonder "Moeder") is van iemand anders: nooit aanroepen.
