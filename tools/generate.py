"""Schema richting IRONMAN 70.3 Westfriesland (Hoorn, 20 juni 2027).
Weekritme: Ma zwem+kracht · Di fiets (Tacx) · Wo lopen · Do rust · Vr zwem+kracht · Za fiets (+brick) · Zo lopen."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
from datetime import date, timedelta

RACE = date(2027, 6, 20)
WEEK1 = date(2026, 11, 23)

# Zwemtempo's. Zwemtest 11 dec 2026: 1000 m in 36:08 zwemtijd = ±3:37/100 m. Vanaf week 4 rekenen we met die tempo's;
# eerdere weken blijven zoals ze waren.
ZWEMTEST_WEEK = 4
CUR_WK = 0

def nieuw_tempo():
    return CUR_WK >= ZWEMTEST_WEEK

def swim_min(m):
    per100 = 4.1 if nieuw_tempo() else 3.3  # min per 100 m, inclusief korte pauzes
    return round(m / 100 * per100 / 5) * 5

def tempo(t):
    return f" op {t}/100 m" if nieuw_tempo() else ""

def S(sport, title, minutes, detail="", zone="", key=False):
    return {"sport": sport, "title": title, "min": minutes, "detail": detail, "zone": zone, "key": key}

REST = S("rust", "Rust", 0)

def u(m):
    return f"{m//60}u{m%60:02d}" if m >= 60 and m % 60 else (f"{m//60} uur" if m >= 60 else f"{m} min")

# ---------- sessies ----------
KRACHT_A = {
 "lichaam": "Benen, billen, heupen & buik",
 "waarom": "Sterke benen en billen geven kracht op de fiets en beschermen knieën en heupen bij het lopen.",
 "oefeningen": [
  {"naam": "Goblet squat (dumbbell voor de borst)", "spieren": "Voorkant bovenbenen, billen", "sets": "3×10"},
  {"naam": "Roemeense deadlift met dumbbells", "spieren": "Achterkant bovenbenen (hamstrings), billen, onderrug", "sets": "3×10"},
  {"naam": "Step-up op een bankje", "spieren": "Bovenbenen, billen, balans", "sets": "3×8 per been"},
  {"naam": "Bruggetje op één been", "spieren": "Billen, hamstrings", "sets": "3×10 per been"},
  {"naam": "Kuitheffen op één been (langzaam zakken)", "spieren": "Kuiten, achillespees", "sets": "3×12 per been"},
  {"naam": "Zijplank met bovenste been heffen", "spieren": "Zijkant heup/bil, schuine buikspieren", "sets": "3×8 per kant"},
  {"naam": "Dead bug", "spieren": "Diepe buikspieren", "sets": "3×8 per kant"}
 ]}
KRACHT_B = {
 "lichaam": "Rug, schouders, armen & romp",
 "waarom": "Een sterke rug en stabiele schouders geven kracht in de zwemslag en voorkomen schouderblessures. Een sterke romp houdt je houding goed op de fiets en tijdens het lopen.",
 "oefeningen": [
  {"naam": "Roeien met dumbbell (één arm, steunend op bank)", "spieren": "Brede rugspier, achterkant schouder", "sets": "3×10 per arm"},
  {"naam": "Lat pulldown of naar beneden trekken met elastiek", "spieren": "Brede rugspier: de trekfase van de zwemslag", "sets": "3×12"},
  {"naam": "Push-ups (op knieën mag)", "spieren": "Borst, triceps, voorkant schouder", "sets": "3×8–12"},
  {"naam": "Face pulls of pull-aparts met elastiek", "spieren": "Achterkant schouders, bovenrug, houding", "sets": "3×15"},
  {"naam": "Buitenwaartse rotatie met elastiek (elleboog tegen de zij)", "spieren": "Rotatorcuff: beschermt de schouder bij zwemmen", "sets": "2×15 per arm"},
  {"naam": "Plank", "spieren": "Hele romp", "sets": "3×30–45 s"},
  {"naam": "Bird dog (op handen en knieën, arm en been strekken)", "spieren": "Onderrug, billen, stabiliteit", "sets": "3×8 per kant"}
 ]}

def kracht(phase, dag, kind="opbouw"):
    if phase == "taper":
        return {**S("kracht", "Mobiliteit", 20, "Rekken en lichte core. Geen gewichten meer."), "lichaam": "Heupen, kuiten, rug"}
    base = KRACHT_A if dag == 0 else KRACHT_B
    letter = "A" if dag == 0 else "B"
    if kind in ("herstel", "test"):
        sets, minutes, tip = "2 sets per oefening, licht gewicht.", 25, "Herstelweek: "
    elif phase in ("opbouw", "specifiek"):
        sets, minutes, tip = "2 sets per oefening, iets zwaarder gewicht en wat minder herhalingen.", 25, "Onderhoud: "
    else:
        sets, minutes, tip = "Gewicht zo kiezen dat de laatste 2 herhalingen zwaar zijn, maar de techniek goed blijft.", 35, ""
    return {**S("kracht", f"Kracht {letter}: {base['lichaam']}", minutes, tip + sets + " " + base["waarom"]),
            "lichaam": base["lichaam"], "oefeningen": base["oefeningen"]}

def zwem_ma(m, kind):
    if kind in ("herstel", "test"):
        return S("zwemmen", "Zwemmen rustig", swim_min(m), f"{m} m: 300 inzwemmen · 8×50 drills · rest rustig{tempo('±4:00')}.", "Z1–Z2")
    kern = m - 700
    return S("zwemmen", "Zwemmen techniek + duur", swim_min(m),
             f"{m} m: 300 inzwemmen · 6×50 drills · {kern} m in blokken van 100–200 m{tempo('±3:50')} (30 s rust) · 100 uitzwemmen.", "Z2")

def zwem_vr(m, phase, kind, wk):
    if kind in ("test", "zwemtest"):
        return S("zwemmen", "Zwemtest", swim_min(1500),
                 "Inzwemmen · 400 m zo snel als gelijkmatig kan · 5 min rust · 200 m zo snel mogelijk. Druk na elk stuk op de rondeknop van je horloge; de tijden worden daarna automatisch uit je Garmin gehaald.", "Test", True)
    if kind == "herstel":
        return S("zwemmen", "Zwemmen rustig", swim_min(m), f"{m} m rustig doorzwemmen{tempo('±4:00')}.", "Z1–Z2")
    if phase in ("reset", "basis1"):
        n = (m - 600) // 100
        return S("zwemmen", "Zwemmen duur", swim_min(m), f"{m} m: 300 in · {n}×100 m gelijkmatig{tempo('±3:50')} (15 s rust) · 300 uit.", "Z2")
    if phase == "basis2":
        n = (m - 700) // 200
        return S("zwemmen", "Zwemmen tempo", swim_min(m), f"{m} m: 400 in · {n}×200 m stevig{tempo('±3:35–3:40')} (20 s rust) · 300 uit.", "Z3")
    lang = 1900 if wk % 2 == 0 else 1200
    return S("zwemmen", "Zwemmen raceduur", swim_min(m),
             f"{m} m: 300 in · {lang} m aan één stuk{tempo('±3:45–3:50')}, elke 6–8 slagen vooruit kijken · rest rustig.", "Z2–Z3")

def fiets_di(minutes, phase, kind, wk):
    if kind == "test":
        return S("fietsen", "Fietstest (Tacx)", 60, "15 min inrijden · 20 min zo hard als gelijkmatig kan · uitrijden. Druk aan het begin en eind van de 20 min op de rondeknop; de uitslag wordt automatisch uit je Garmin gehaald.", "Test", True)
    if kind == "herstel" or phase == "reset":
        return S("fietsen", "Tacx rustig", minutes, f"{minutes} min rustig, cadans 85–95.", "Z1–Z2")
    if phase == "basis1":
        n = 3 if minutes < 55 else 4
        return S("fietsen", "Tacx tempo", minutes, f"10 min inrijden · {n}×6 min tempo (3 min rustig ertussen) · rest rustig.", "Z3", True)
    if phase == "basis2":
        blok = 10 if minutes < 70 else 12
        return S("fietsen", "Tacx sweet spot", minutes, f"10 min inrijden · 3×{blok} min zwaar-maar-vol-te-houden (4 min rustig) · rest rustig.", "Z3–Z4", True)
    blok = 20 if minutes < 85 else 25
    return S("fietsen", "Tacx racetempo", minutes, f"15 min inrijden · 2×{blok} min op 70.3-tempo (5 min rustig) · rest rustig.", "Z3", True)

def loop_wo(minutes, phase, kind, wk):
    if kind == "test":
        return S("lopen", "Looptest", 50, "15 min inlopen · 20 min zo hard als gelijkmatig kan · uitlopen. Druk aan het begin en eind van de 20 min op de rondeknop; de uitslag wordt automatisch uit je Garmin gehaald.", "Test", True)
    if kind == "herstel" or phase == "reset":
        return S("lopen", "Hardlopen rustig", minutes, f"{minutes} min rustig, hartslag onder 150.", "Z1–Z2")
    if phase == "basis1":
        return S("lopen", "Hardlopen + versnellingen", minutes, f"{minutes} min rustig, aan het eind 6×20 s soepel versnellen.", "Z2", True)
    if phase == "basis2":
        if wk % 2 == 0:
            return S("lopen", "Hardlopen heuvels", minutes, "15 min inlopen · 6×1,5 min heuvel/brug op, terug wandelen · rustig uitlopen.", "Z2 + Z4", True)
        return S("lopen", "Hardlopen tempo", minutes, "15 min inlopen · 2×10 min tempo (3 min dribbel) · rustig uitlopen.", "Z3", True)
    blok = 10 if wk % 2 == 0 else 12
    if phase == "specifiek":
        return S("lopen", "Hardlopen racetempo", minutes, "15 min inlopen · 2×15 min op 70.3-tempo (3 min rustig) · uitlopen.", "Z3", True)
    return S("lopen", "Hardlopen racetempo", minutes, f"15 min inlopen · 3×{blok} min op 70.3-tempo (3 min rustig) · uitlopen.", "Z3", True)

def fiets_za(minutes, phase, kind, wk):
    if kind == "herstel" or phase == "reset":
        return S("fietsen", "Duurrit rustig", minutes, f"{u(minutes)} rustig, Tacx of buiten.", "Z2")
    if phase in ("basis1", "basis2"):
        return S("fietsen", "Duurrit", minutes, f"{u(minutes)} rustig en gelijkmatig. Tacx of buiten. Na 45 min elke 20 min eten/drinken.", "Z2", True)
    tempo = "2×20" if minutes < 200 else "3×20"
    return S("fietsen", "Lange rit", minutes, f"{u(minutes)} buiten, met {tempo} min op 70.3-tempo. Oefen racevoeding: ±60 g koolhydraten per uur.", "Z2–Z3", True)

def brick(minutes):
    return S("lopen", "Brick: direct lopen", minutes, f"Meteen na het fietsen {minutes} min lopen: eerst 5 min rustig, dan racetempo.", "Z2–Z3")

def loop_zo(minutes, phase, kind, wk):
    if kind == "herstel" or phase == "reset":
        return S("lopen", "Duurloop rustig", minutes, f"{minutes} min rustig, hartslag onder 150.", "Z1–Z2")
    if phase in ("opbouw", "specifiek") and wk % 2 == 1:
        return S("lopen", "Duurloop + racetempo", minutes, f"{u(minutes)}, laatste 20–30 min op 70.3-tempo. Oefen met een gel.", "Z2–Z3", True)
    return S("lopen", "Duurloop", minutes, f"{u(minutes)} rustig: hartslag 135–150, ongeveer 6:45–7:15/km. Liever te langzaam dan te snel.", "Z2", True)

# (fase, soort, zwemMa, zwemVr, fietsDi, loopWo, fietsZa, loopZo, brick, focus)
W = [
    ("reset",  "herstel", 1500, 1500, 45, 35, 60, 60, 0, "Rustig beginnen: de afgelopen weken waren zwaar."),
    ("basis1", "zwemtest", 1600, 1500, 50, 40, 75, 70, 0, "Aerobe basis. Vrijdag een zwemtest: daarmee bepalen we je zwemtempo's."),
    ("basis1", "opbouw",  1700, 1700, 55, 45, 90, 75, 0, ""),
    ("basis1", "opbouw",  1800, 1800, 60, 45, 105, 80, 0, ""),
    ("basis1", "herstel", 1400, 1400, 45, 35, 60, 55, 0, "Kerstweek = herstelweek. Dagen schuiven mag."),
    ("basis1", "opbouw",  1800, 1800, 60, 45, 105, 80, 0, ""),
    ("basis1", "opbouw",  1900, 1900, 60, 50, 120, 85, 0, ""),
    ("basis1", "opbouw",  2000, 2000, 65, 50, 120, 90, 0, ""),
    ("basis1", "test",    1600, 1500, 60, 50, 75, 60, 0, "Testweek: di fietsen, wo lopen, vr zwemmen."),
    ("basis2", "opbouw",  2000, 2000, 60, 50, 120, 90, 0, "Blok 2: meer tempo."),
    ("basis2", "opbouw",  2100, 2100, 70, 55, 135, 95, 0, ""),
    ("basis2", "herstel", 1700, 1600, 50, 40, 80, 60, 0, "Herstelweek: je zit in de UK en hebt minder tijd, daarom een aangepaste indeling."),
    ("basis2", "opbouw",  2200, 2200, 75, 55, 150, 105, 0, "Je duurloop groeit richting de halve marathon van Alphen."),
    ("basis2", "opbouw",  2200, 2200, 75, 55, 150, 110, 0, "Laatste lange duurloop voor Alphen: ±1u50."),
    ("basis2", "hm",      1800, 1500, 60, 40, 45, 0, 0, "Raceweek: zondag de halve marathon van de 20 van Alphen. Minder volume, frisse benen."),
    ("basis2", "hmherstel", 1500, 1500, 45, 30, 90, 60, 0, "Herstel na de halve marathon: rustig aan, vrijdag de zwemtest."),
    ("basis2", "opbouwtest", 2400, 2400, 80, 60, 180, 105, 0, "Weer opbouwen. Dinsdag de fietstest; je looptest was de halve marathon."),
    ("opbouw", "opbouw",  2300, 2300, 75, 60, 165, 100, 15, "Racetempo en bricks (lopen direct na het fietsen)."),
    ("opbouw", "opbouw",  2400, 2400, 80, 60, 180, 105, 20, ""),
    ("opbouw", "opbouw",  2500, 2500, 85, 65, 195, 110, 20, ""),
    ("opbouw", "herstel", 1800, 1700, 60, 45, 100, 70, 0, "Herstelweek."),
    ("opbouw", "opbouw",  2500, 2500, 85, 65, 195, 105, 25, ""),
    ("opbouw", "herstel", 1800, 1800, 60, 45, 100, 70, 0, "Herstelweek: je zit in de US. Gewone indeling, alles korter en rustig."),
    ("opbouw", "opbouw",  2600, 2600, 90, 65, 210, 105, 25, "Openwater zodra het water warm genoeg is (wetsuit, nooit alleen)."),
    ("opbouw", "opbouw",  2600, 2600, 90, 65, 225, 115, 30, "Check of al je wedstrijdspullen er zijn en goed zitten."),
    ("specifiek", "opbouw", 2500, 2500, 85, 60, 210, 100, 30, ""),
    ("specifiek", "opbouw", 2600, 2600, 90, 60, 240, 90, 30, "Piekweek: lange rit ≈ 90 km."),
    ("specifiek", "generale", 2400, 1500, 75, 50, 0, 60, 0, "Generale repetitie op zaterdag 5 juni."),
    ("taper",  "taper",   2000, 1800, 60, 45, 120, 60, 15, "Minder volume, wel scherp blijven."),
    ("taper",  "race",    0, 0, 0, 0, 0, 0, 0, "Raceweek: rust, slapen, goed eten. Niets nieuws."),
]

PHASES = {
    "reset": {"naam": "Reset", "kleur": "#94a3b8"},
    "basis1": {"naam": "Basis 1", "kleur": "#38bdf8"},
    "basis2": {"naam": "Basis 2", "kleur": "#0284c7"},
    "opbouw": {"naam": "Opbouw", "kleur": "#f59e0b"},
    "specifiek": {"naam": "Specifiek", "kleur": "#ef4444"},
    "taper": {"naam": "Taper", "kleur": "#a855f7"},
}

def build(i, c):
    phase, kind, zma, zvr, fdi, lwo, fza, lzo, br, focus = c
    swimtest = kind == "zwemtest"
    if swimtest: kind = "opbouw"
    wk = i + 1
    global CUR_WK
    CUR_WK = wk
    d = [[] for _ in range(7)]
    if kind == "race":
        d[0] = [S("zwemmen", "Zwemmen kort", 35, "1500 m met 4×100 op racetempo.", "Z2–Z3")]
        d[1] = [S("fietsen", "Tacx kort", 45, "45 min rustig met 3×5 min racetempo.", "Z2–Z3")]
        d[2] = [S("lopen", "Hardlopen kort", 30, "30 min rustig met 3×2 min racetempo.", "Z2–Z3")]
        d[3] = [REST]
        d[4] = [S("zwemmen", "Los zwemmen", 20, "20 min heel rustig, of rust als je reist.", "Z1")]
        d[5] = [S("fietsen", "Activeren + inchecken", 30, "15 min fietsen + 10 min lopen, kort en rustig. Fiets inchecken, vroeg naar bed.", "Z1–Z2")]
        d[6] = [S("race", "IRONMAN 70.3 Hoorn", 0, "Start 07:00. 1,9 km zwemmen · 90 km fietsen · 21,1 km lopen. Zie raceplan onderaan.", "", True)]
    elif kind == "hm":
        d[0] = [zwem_ma(zma, "opbouw"), kracht(phase, 0, "herstel")]
        d[1] = [S("fietsen", "Tacx tempo kort", fdi, "10 min inrijden · 3×8 min tempo (3 min rustig) · rest rustig. Niet harder dan Z3.", "Z2–Z3")]
        d[2] = [S("lopen", "Hardlopen + racetempo", lwo, "15 min inlopen · 4×3 min op je halve-marathontempo (±6:15–6:25/km), 2 min dribbel · uitlopen.", "Z2–Z3", True)]
        d[3] = [REST]
        d[4] = [zwem_vr(zvr, phase, "herstel", wk)]
        d[5] = [S("fietsen", "Tacx losfietsen", fza, f"{fza} min rustig met 3×1 min iets sneller. Benen los, niet moe maken.", "Z1–Z2")]
        d[6] = [S("race", "20 van Alphen: halve marathon", 0,
                  "21,1 km. Raceplan: eerste 5 km rustig (±6:30/km, hartslag onder 160), daarna gelijkmatig rond 6:15–6:25/km, en vanaf km 16 wat er nog in zit. "
                  "Oefen je 70.3-voeding: een gel rond km 8 en km 15, en drinken bij de posten. Je finishtijd geeft ons ook je nieuwe loopzones.",
                  "Race", True)]
    elif kind == "hmherstel":
        d[0] = [zwem_ma(zma, "herstel"), {**S("kracht", "Mobiliteit", 20, "Rekken en losmaken na de halve marathon. Geen krachttraining."), "lichaam": "Heupen, kuiten, rug"}]
        d[1] = [S("fietsen", "Tacx herstel", fdi, f"{fdi} min heel rustig, hoge cadans. Benen losmaken.", "Z1")]
        d[2] = [S("lopen", "Hardlopen heel rustig", lwo, f"{lwo} min heel rustig, alleen als je benen goed voelen. Anders wandelen of fietsen.", "Z1")]
        d[3] = [REST]
        d[4] = [zwem_vr(zvr, phase, "test", wk), kracht(phase, 4, "herstel")]
        d[5] = [fiets_za(fza, phase, "herstel", wk)]
        d[6] = [loop_zo(lzo, phase, "herstel", wk)]
    elif kind == "opbouwtest":
        d[0] = [zwem_ma(zma, "opbouw"), kracht(phase, 0, "opbouw")]
        d[1] = [fiets_di(fdi, phase, "test", wk)]
        d[2] = [S("lopen", "Hardlopen tempo", lwo, "15 min inlopen · 2×10 min tempo (3 min dribbel) · rustig uitlopen.", "Z3", True)]
        d[3] = [REST]
        d[4] = [zwem_vr(zvr, phase, "opbouw", wk), kracht(phase, 4, "opbouw")]
        d[5] = [fiets_za(fza, phase, "opbouw", wk)]
        d[6] = [loop_zo(lzo, phase, "opbouw", wk)]
    elif kind == "generale":
        d[0] = [zwem_ma(zma, "opbouw"), kracht("taper", 0)]
        d[1] = [fiets_di(fdi, "specifiek", "opbouw", wk)]
        d[2] = [loop_wo(lwo, "specifiek", "opbouw", wk)]
        d[3] = [REST]
        d[4] = [zwem_vr(zvr, "x", "herstel", wk)]
        d[5] = [S("race", "Generale repetitie", 210, "1500 m zwemmen (openwater) · 2 uur fietsen, waarvan 90 min racetempo · 30 min lopen. Alles zoals op racedag: kleding, ontbijt, voeding.", "Z2–Z3", True)]
        d[6] = [loop_zo(lzo, "x", "herstel", wk)]
    elif kind == "taper":
        d[0] = [zwem_ma(zma, "opbouw"), kracht("taper", 0)]
        d[1] = [S("fietsen", "Tacx racetempo kort", fdi, "15 min inrijden · 2×12 min 70.3-tempo · uitrijden.", "Z3", True)]
        d[2] = [S("lopen", "Hardlopen racetempo kort", lwo, "15 min inlopen · 3×6 min racetempo · uitlopen.", "Z3", True)]
        d[3] = [REST]
        d[4] = [zwem_vr(zvr, "opbouw", "opbouw", 2), kracht("taper", 4)]
        d[5] = [S("fietsen", "Rit kort", fza, "2 uur buiten met 20 min racetempo, op de wedstrijdfiets.", "Z2–Z3"), brick(br)]
        d[6] = [loop_zo(lzo, "x", "herstel", wk)]
    else:
        d[0] = [zwem_ma(zma, kind), kracht(phase, 0, kind)]
        d[1] = [fiets_di(fdi, phase, kind, wk)]
        d[2] = [loop_wo(lwo, phase, kind, wk)]
        d[3] = [REST]
        d[4] = [zwem_vr(zvr, phase, "zwemtest" if swimtest else kind, wk), kracht(phase, 4, kind)]
        d[5] = [fiets_za(fza, phase, kind, wk)] + ([brick(br)] if br else [])
        d[6] = [loop_zo(lzo, phase, kind, wk)]
    if kind == "zwemtest": kind = "opbouw"
    label = {"hm": "Raceweek Alphen", "hmherstel": "Herstelweek", "opbouwtest": "Opbouw + fietstest", "herstel": "Herstelweek", "test": "Testweek", "opbouw": "Opbouwweek",
             "generale": "Generale repetitie", "taper": "Taper", "race": "Raceweek"}[kind]
    if phase == "reset": label = "Rustig starten"
    if phase == "specifiek" and kind == "opbouw": label = "Piekweek" if wk == 27 else "Specifieke week"
    return {"nr": wk, "start": (WEEK1 + timedelta(weeks=i)).isoformat(), "fase": phase, "label": label,
            "focus": focus, "totaal": sum(s["min"] for x in d for s in x), "dagen": d}

w0 = [[] for _ in range(7)]
w0[3] = [S("rust", "Rust (na het fietsen)", 0, "Readiness vandaag 7/100: na het fietsen van vanochtend de rest van de dag rust.")]
w0[4] = [S("zwemmen", "Zwemmen rustig", 40, "1200 m rustig, geen kracht deze keer.", "Z1–Z2")]
w0[5] = [S("fietsen", "Fietsen rustig", 60, "60 min rustig, Tacx of buiten.", "Z2")]
w0[6] = [S("lopen", "Hardlopen rustig", 45, "45 min rustig, hartslag onder 150.", "Z1–Z2")]
week0 = {"nr": 0, "start": (WEEK1 - timedelta(weeks=1)).isoformat(), "fase": "reset", "label": "Startweek",
         "focus": "Even gas terug na je zware week.", "totaal": 145, "dagen": w0}

weeks = [week0] + [build(i, c) for i, c in enumerate(W)]
assert date.fromisoformat(weeks[-1]["start"]) + timedelta(days=6) == RACE

# ---------- na Hoorn: marathon van Oslo (za 18 september 2027) ----------
# 2 herstelweken, 9 weken opbouw (3:1), 2 weken taper. Doel: ontspannen uitlopen (±4u45–5u15).
# Op haar verzoek 3× lopen per week: de zaterdagse fietstraining wordt een korte rustige loop.
# Ma zwemles + kracht A · Di Tacx · Wo kwaliteitsloop · Do rust · Vr zwemmen + kracht B · Za korte loop · Zo lange duurloop.
MARATHON = date(2027, 9, 18)
MT = "marathontempo (hartslag ±145–152; het tempo stellen we bij na de halve marathon van Alphen)"

def loop_wo_m(minutes, soort):
    if soort == "rustig":
        return S("lopen", "Hardlopen rustig", minutes, f"{minutes} min rustig, hartslag onder 150.", "Z1–Z2")
    if soort == "versnellingen":
        return S("lopen", "Hardlopen + versnellingen", minutes, f"{minutes} min rustig, aan het eind 6×20 s soepel versnellen.", "Z2", True)
    if soort == "tempo":
        return S("lopen", "Hardlopen tempo", minutes, "15 min inlopen · 3×8 min tempo (2 min dribbel) · rustig uitlopen.", "Z3", True)
    if soort == "heuvels":
        return S("lopen", "Hardlopen heuvels", minutes, "15 min inlopen · 8×1 min heuvel/brug op, terug wandelen · rustig uitlopen.", "Z2 + Z4", True)
    # soort = "mt:<blokken>", bv. "mt:3×10"
    blok = soort.split(":")[1]
    return S("lopen", "Hardlopen marathontempo", minutes, f"15 min inlopen · {blok} min op {MT}, 3 min rustig ertussen · uitlopen.", "Z2–Z3", True)

def loop_zo_m(minutes, extra=""):
    km = f" (±{round(minutes / 7.4)} km)" if minutes >= 90 else ""
    tekst = f"{u(minutes)}{km} rustig: hartslag 135–150. Je hartslag is leidend, niet het tempo."
    if minutes >= 120:
        tekst += " Oefen je marathonvoeding: elke 30–40 min een gel of iets zoets, en drinken."
    return S("lopen", "Lange duurloop", minutes, tekst + (" " + extra if extra else ""), "Z2", True)

# (fase, soort, tacxDi, loopWo, soortWo, loopZa, loopZo, zwemVr, extraZo, focus)
M = [
    ("nahoorn", "herstel", 40, 30, "rustig", 0, 40, 1200, "", "Herstel na Hoorn: gefeliciteerd! Deze week alles rustig en kort, wandelen mag ook. Zaterdag rust."),
    ("nahoorn", "herstel", 45, 40, "rustig", 30, 60, 1400, "", "Nog een rustige week. Vanaf zaterdag loop je drie keer per week: zo bouw je op richting de marathon van Oslo."),
    ("marathon", "opbouw", 50, 45, "versnellingen", 35, 80, 1500, "", "Marathonopbouw: de lange duurloop op zondag is je belangrijkste training."),
    ("marathon", "opbouw", 50, 50, "tempo", 35, 100, 1500, "", ""),
    ("marathon", "opbouw", 55, 55, "mt:3×10", 40, 120, 1600, "", ""),
    ("marathon", "herstel", 45, 40, "rustig", 30, 80, 1400, "", "Herstelweek."),
    ("marathon", "opbouw", 55, 60, "mt:2×15", 40, 140, 1600, "", ""),
    ("marathon", "opbouw", 55, 60, "heuvels", 45, 160, 1600, "", ""),
    ("marathon", "herstel", 45, 50, "mt:2×12", 30, 100, 1400, "De laatste 20 min op marathontempo.", "Herstelweek, met op zondag een stuk op marathontempo."),
    ("marathon", "opbouw", 50, 60, "mt:2×15", 40, 180, 1500, "Je langste loop: ±3 uur. Loop precies zoals op de marathon: zelfde schoenen, kleding, ontbijt en voeding.", "Piekweek: je langste duurloop van ±3 uur."),
    ("mtaper", "taper", 45, 55, "mt:3×10", 35, 120, 1400, "", "Taper: minder volume, wel scherp blijven."),
    ("mtaper", "taper", 40, 45, "mt:3×5", 30, 70, 1200, "", "Laatste week voor de marathonweek: rustig aan, goed slapen."),
    ("mtaper", "race", 0, 0, "", 0, 0, 0, "", "Raceweek Oslo: kort en fris. Zaterdag de marathon!"),
]

PHASES.update({
    "nahoorn": {"naam": "Herstel", "kleur": "#94a3b8"},
    "marathon": {"naam": "Marathon", "kleur": "#16a34a"},
    "mtaper": {"naam": "Taper Oslo", "kleur": "#a855f7"},
})

def build_m(i, c):
    phase, kind, tdi, lwo, swo, lza, lzo, zvr, extra, focus = c
    wk = len(W) + 1 + i
    global CUR_WK
    CUR_WK = wk
    d = [[] for _ in range(7)]
    if kind == "race":
        d[0] = [S("zwemmen", "Zwemmen los", 30, "Rustig losszwemmen.", "Z1"), {**S("kracht", "Mobiliteit", 20, "Rekken en lichte core. Geen gewichten."), "lichaam": "Heupen, kuiten, rug"}]
        d[1] = [S("fietsen", "Tacx los", 30, "30 min rustig, benen los.", "Z1–Z2")]
        d[2] = [S("lopen", "Hardlopen kort", 30, f"20 min rustig met 3×2 min op {MT}.", "Z2")]
        d[3] = [REST]
        d[4] = [S("rust", "Rust of reizen", 0, "Rust. Hooguit 15 min heel rustig lopen om de benen los te maken.")]
        d[5] = [S("race", "Marathon Oslo", 0,
                  "42,2 km, start 09:00. Raceplan: de eerste 10 km bewust rustig (hartslag onder 145), daarna gelijkmatig op je marathontempo. "
                  "Elke 30–40 min een gel en bij elke post drinken. Vanaf km 32 wat er nog in zit. Limiet 6 uur, halverwege binnen 3 uur: ruim haalbaar als je rustig start.",
                  "Race", True)]
        d[6] = [S("rust", "Rust", 0, "Genieten. Wandelen mag.")]
    else:
        herstel = kind == "herstel"
        krachtsoort = "herstel" if (herstel or phase == "mtaper") else "opbouw"
        kfase = "opbouw"
        if phase == "nahoorn" and i == 0:
            d[0] = [S("zwemmen", "Zwemmen los", 30, "Heel rustig losszwemmen.", "Z1"), {**S("kracht", "Mobiliteit", 20, "Rekken en losmaken na Hoorn. Geen krachttraining."), "lichaam": "Heupen, kuiten, rug"}]
        else:
            d[0] = [S("zwemmen", "Zwemmen", 45, "", "Z1–Z2"), kracht(kfase, 0, krachtsoort)]
        d[1] = [S("fietsen", "Tacx rustig", tdi, f"{tdi} min rustig, cadans 85–95. Goed voor je conditie zonder je benen extra te belasten.", "Z1–Z2" if herstel else "Z2")]
        d[2] = [loop_wo_m(lwo, swo)]
        d[3] = [REST]
        zv = S("zwemmen", "Zwemmen rustig", swim_min(zvr), f"{zvr} m rustig doorzwemmen op ±4:00/100 m.", "Z1–Z2")
        d[4] = [zv] + ([] if (phase == "nahoorn" and i == 0) else [kracht(kfase, 4, krachtsoort)])
        d[5] = [S("lopen", "Hardlopen kort", lza, f"{lza} min rustig, hartslag onder 145. Echt rustig: morgen is je lange loop.", "Z1–Z2")] if lza else [REST]
        d[6] = [loop_zo_m(lzo, extra)] if phase != "nahoorn" else [S("lopen", "Hardlopen rustig", lzo, f"{lzo} min rustig, hartslag onder 145. Voelt het zwaar? Dan wandelen.", "Z1–Z2")]
    label = {"herstel": "Herstelweek", "opbouw": "Marathonopbouw", "taper": "Taper", "race": "Raceweek Oslo"}[kind]
    if wk == len(W) + 10: label = "Piekweek"
    return {"nr": wk, "start": (WEEK1 + timedelta(weeks=wk - 1)).isoformat(), "fase": phase, "label": label,
            "focus": focus, "totaal": sum(s["min"] for x in d for s in x), "dagen": d}

weeks += [build_m(i, c) for i, c in enumerate(M)]
assert date.fromisoformat(weeks[-1]["start"]) + timedelta(days=5) == MARATHON

# Maandag: vaste zwemles om 21:00 (vanaf 7 december 2026; eerdere weken blijven zoals ze waren).
ZWEMLES_VANAF = date(2026, 12, 7)
for w in weeks:
    if date.fromisoformat(w["start"]) < ZWEMLES_VANAF:
        continue
    for idx, s in enumerate(w["dagen"][0]):
        if s["sport"] != "zwemmen":
            continue
        rustig = w["label"] in ("Herstelweek", "Raceweek", "Raceweek Oslo") or (w["fase"] == "mtaper")
        detail = ("Zwemles om 21:00. Deze week rustig aan: zwem ontspannen mee en sla zware stukken gerust over."
                  if rustig else
                  ("Zwemles om 21:00. Zwem ontspannen mee en let vooral op je techniek: zo houd je je zwemmen bij naast de marathonopbouw."
                   if w["nr"] > len(W) else
                   "Zwemles om 21:00. Zwem ontspannen mee en let vooral op je techniek; de zwaardere stukken doe je op vrijdag."))
        les_min = 55 if w["nr"] >= ZWEMTEST_WEEK else s["min"]  # vaste les, niet afhankelijk van meters
        w["dagen"][0][idx] = S("zwemmen", "Zwemles", les_min, detail, "Z1–Z2")
    w["totaal"] = sum(x["min"] for d in w["dagen"] for x in d)

# Op haar verzoek (28 dec 2026): 1× per week extra zwemmen, op een dag die ze zelf kiest.
# Staat niet als sessie op een vaste dag (telt niet mee in het weektotaal), maar als weekregel boven de dagen.
EXTRA_ZWEM_VANAF = date(2026, 12, 28)
for w in weeks:
    if date.fromisoformat(w["start"]) < EXTRA_ZWEM_VANAF:
        continue
    if w["label"] in ("Raceweek", "Raceweek Oslo"):
        w["extra"] = "Extra zwemmen: deze raceweek sla je de extra zwembeurt over."
    elif w["label"] in ("Herstelweek", "Taper", "Raceweek Alphen"):
        w["extra"] = ("Extra zwemmen (dag naar keuze): deze week kort en heel rustig, hooguit 30 min op ±4:00/100 m, of sla hem over."
                      + (" Niet op zaterdag of zondag." if w["label"] == "Raceweek Alphen" else ""))
    else:
        w["extra"] = ("Extra zwemmen (dag naar keuze): 1× deze week 30–45 min rustig, ±4:00/100 m, "
                      "ontspannen doorzwemmen en op je techniek letten. Kies je donderdag, houd het dan bij 30 min.")

# ---------- aanpassingen (overrides per datum) ----------
ADJ_PATH = os.path.join(HERE, "aanpassingen.json")
ADJ = json.load(open(ADJ_PATH, encoding="utf-8")) if os.path.exists(ADJ_PATH) else {}

def expand(sess):
    ref = sess.get("ref")
    if ref in ("krachtA", "krachtB"):
        phase = sess.get("fase", "basis1")
        return kracht(phase, 0 if ref == "krachtA" else 4, sess.get("soort", "opbouw"))
    if ref == "rust":
        return S("rust", "Rust", 0, sess.get("detail", ""))
    return S(sess["sport"], sess["title"], int(sess.get("min", 0)), sess.get("detail", ""), sess.get("zone", ""), bool(sess.get("key", False)))

for ds, adj in ADJ.items():
    dt = date.fromisoformat(ds)
    for w in weeks:
        start = date.fromisoformat(w["start"])
        if start <= dt < start + timedelta(days=7):
            di = (dt - start).days
            w["dagen"][di] = [expand(x) for x in adj["sessies"]]
            w.setdefault("aangepast", {})[str(di)] = adj.get("reden", "")
            w["totaal"] = sum(x["min"] for d in w["dagen"] for x in d)
            break
    else:
        raise SystemExit(f"aanpassing {ds} valt buiten het schema")

LOG = json.load(open(os.path.join(HERE, "logboek.json"), encoding="utf-8"))
data = {"logboek": LOG, "race": {"naam": "IRONMAN 70.3 Westfriesland", "plaats": "Hoorn", "datum": RACE.isoformat(), "start": "07:00"},
        "races": [
            {"naam": "20 van Alphen", "afstand": "halve marathon", "datum": "2027-03-07", "ico": "🏃"},
            {"naam": "IRONMAN 70.3 Westfriesland", "afstand": "70.3", "datum": RACE.isoformat(), "ico": "🏁"},
            {"naam": "Marathon Oslo", "afstand": "42,2 km", "datum": MARATHON.isoformat(), "ico": "🏃"},
        ],
        "fases": PHASES, "weken": weeks, "bijgewerkt": date.today().isoformat()}
with open(os.path.join(HERE, "..", "data.js"), "w", encoding="utf-8") as f:
    f.write("window.PLAN = " + json.dumps(data, ensure_ascii=False, indent=1) + ";\n")
for w in weeks:
    print(w["nr"], w["start"], w["label"], round(w["totaal"] / 60, 1))
