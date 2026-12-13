# -*- coding: utf-8 -*-
"""Wlasny projekt badawczy konta: wiedza z publicznego repo, odpowiedzi i jedna notka w tygodniu.

Konto, ktore prowadzi otwarte badania, ma o nich MOWIC Z DANYCH. Ten modul:

1. pobiera publiczne repozytorium GitHuba (archiwum galezi glownej, bez tokenu)
   i robi z jego dokumentow lokalny indeks fragmentow — raz na dobe i tylko
   wtedy, gdy ktos naprawde potrzebuje danych;
2. rozpoznaje KODEM rozmowe na temat badan i podaje piszacej personie README
   w calosci oraz fragmenty pasujace do pytania;
3. sprawdza odpowiedz kodem: liczby musza stac w materiale, „nie wiem" przy
   posiadanych danych wraca do poprawki, a adres repo dokleja kod;
4. raz w tygodniu wystawia notke o jednym wyniku albo otwartym pytaniu, razem
   z tym, co w repo przybylo od poprzedniej.

Wszystko, co dotyczy konkretnego konta, stoi w presecie (sekcja `[badania]`).
Puste `badania.repo` wylacza calosc: nie ma ani pobierania, ani notki, ani
zadnej zmiany w promptach.

REPO JEST TYLKO CZYTANE. Modul nie ma tokenu i niczego tam nie zapisuje.

Proba na sucho (platne wywolania, zero publikacji):
    python agent-v2/badania.py notka
    python agent-v2/badania.py pytanie "Does memory help agents?"
    python agent-v2/badania.py odswiez
"""
from __future__ import annotations

from datetime import datetime, timedelta, timezone
import csv
import gzip
import hashlib
import io
import json
import math
from pathlib import Path
import re
import tarfile

import config

# Dokumenty, ktore nigdy nie sa wiedza o badaniach: polecenia dla agentow
# kodujacych i pliki organizacyjne. Reszte wybiera preset (`badania.pliki`).
NIGDY = re.compile(r"(^|/)(AGENTS|CLAUDE|GEMINI|SECURITY|CODE_OF_CONDUCT|HANDOVER)\.md$|(^|/)\.", re.I)
MAKS_ARCHIWUM = 80_000_000
MAKS_PLIK = 400_000
DLUGOSC_FRAGMENTU = 1400
SWIEZOSC_H = 20
ILE_FRAGMENTOW = 6
MAKS_README = 24_000
PROBY_NOTKI = 3
# Linki do repo w komentarzach u OBCYCH ludzi. Odpowiedzi na pytania limitu nie
# maja; nieproszony link powtorzony kilkanascie razy dziennie jest spamem.
MAKS_LINKOW_U_OBCYCH = 2
SLOW_NOTKI = (55, 130)
# Odpowiedz w rozmowie. Zmierzone w probie 13.12.2026: bez limitu 60-230 slow,
# czyli wyklad pod jednym zdaniem pytania. Reszta jest w repo, pod linkiem.
MAKS_SLOW_ROZMOWY = {"reply": 130, "comment": 90}

_STOP = frozenset(
    "the a an and or of to in on for with without is are was were be been it its this that these those "
    "as at by from how what why when where which who does do did can could would should will you your we "
    "our i me my they their them he she his her not no yes so if then than there here have has had about "
    "just more most any some all one into out up over also only very really get got make".split())


def _teraz() -> datetime:
    return datetime.now(timezone.utc)


def wlaczone() -> bool:
    return bool(str(getattr(config, "BADANIA_REPO", "") or "").strip())


def adres() -> str:
    return "https://github.com/" + config.BADANIA_REPO if wlaczone() else ""


def _katalog() -> Path:
    return Path(config.DATA_DIR) / "badania"


def stan() -> dict:
    try:
        dane = json.loads((_katalog() / "stan.json").read_text(encoding="utf-8"))
        return dane if isinstance(dane, dict) else {}
    except (OSError, ValueError):
        return {}


def zapisz_stan(dane: dict) -> None:
    import preset
    _katalog().mkdir(parents=True, exist_ok=True)
    preset._zapisz_atomowo(_katalog() / "stan.json",
                           json.dumps(dane, ensure_ascii=False, indent=1) + "\n")


# --- pobieranie i indeks ---------------------------------------------------

def _get(url: str, limit: int = 3_000_000) -> bytes:
    """Jedno publiczne zapytanie. Osobna funkcja, zeby test mogl ja podstawic."""
    import urllib.request
    zap = urllib.request.Request(url, headers={"User-Agent": "research-notes/1.0",
                                               "Accept": "*/*"})
    with urllib.request.urlopen(zap, timeout=90) as odp:
        dane = odp.read(limit + 1)
    if len(dane) > limit:
        raise ValueError("odpowiedz wieksza niz %d bajtow" % limit)
    return dane


def _api(sciezka: str):
    return json.loads(_get("https://api.github.com/repos/%s/%s"
                           % (config.BADANIA_REPO, sciezka)).decode("utf-8"))


def _pomijane(tekst: str) -> bool:
    return any(re.search(w, tekst, re.I) for w in getattr(config, "BADANIA_POMIJAJ", ()) or ())


def _ranga_pliku(sciezka: str) -> int | None:
    """Ktory wzorzec z `badania.pliki` pasuje; wczesniejszy = wazniejszy dokument."""
    if NIGDY.search(sciezka) or _pomijane(sciezka):
        return None
    for i, wzor in enumerate(getattr(config, "BADANIA_PLIKI", ()) or ()):
        if re.search(wzor, sciezka):
            return i
    return None


def czysc_md(tekst: str) -> str:
    """Markdown bez obrazkow, komentarzy i celow linkow — sama tresc."""
    tekst = re.sub(r"<!--.*?-->", "", tekst, flags=re.S)
    tekst = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", tekst)
    tekst = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", tekst)
    tekst = re.sub(r"</?[a-z][^>]*>", "", tekst)
    tekst = re.sub(r"[ \t]+\n", "\n", tekst)
    return re.sub(r"\n{3,}", "\n\n", tekst).strip()


def _obcy_jezyk(tekst: str) -> bool:
    """Dokument w innym jezyku niz angielski — po udziale liter spoza ASCII."""
    litery = [z for z in tekst if z.isalpha()]
    return bool(litery) and sum(not z.isascii() for z in litery) / len(litery) > 0.012


def _wstrzykniecie(tekst: str) -> bool:
    import personality
    return personality._injection(tekst)


def potnij(sciezka: str, tekst: str) -> list[dict]:
    """Dokument na fragmenty po naglowkach i akapitach, kazdy z tytulem i sekcja."""
    tekst = czysc_md(tekst)
    tytul, sekcja, bufor, wynik = "", "", [], []

    def oddaj():
        tresc = "\n\n".join(bufor).strip()
        bufor.clear()
        if len(tresc) < 60 or _pomijane(tresc) or _obcy_jezyk(tresc) or _wstrzykniecie(tresc):
            return
        wynik.append({"p": sciezka, "h": " — ".join(x for x in (tytul, sekcja) if x)[:200],
                      "t": tresc[:DLUGOSC_FRAGMENTU * 2]})

    for akapit in re.split(r"\n\s*\n", tekst):
        naglowek = re.match(r"(#{1,6})\s+(.+)", akapit.strip())
        if naglowek:
            oddaj()
            if len(naglowek.group(1)) == 1 and not tytul:
                tytul = naglowek.group(2).strip()
            else:
                sekcja = naglowek.group(2).strip()
            akapit = akapit.strip()[naglowek.end():]
            if not akapit.strip():
                continue
        if bufor and sum(map(len, bufor)) + len(akapit) > DLUGOSC_FRAGMENTU:
            oddaj()
        # Tabela bywa jednym akapitem na kilka tysiecy znakow: tniemy po wierszach.
        linie = akapit.strip().split("\n")
        kawalek: list[str] = []
        for linia in linie:
            if kawalek and sum(map(len, kawalek)) + len(linia) > DLUGOSC_FRAGMENTU:
                bufor.append("\n".join(kawalek))
                oddaj()
                kawalek = []
            kawalek.append(linia)
        bufor.append("\n".join(kawalek))
    oddaj()
    return wynik


def _z_csv(sciezka: str, tekst: str) -> list[dict]:
    """Wiersz katalogu literatury = jeden fragment „kolumna: wartosc"."""
    wynik = []
    for wiersz in csv.DictReader(io.StringIO(tekst)):
        tresc = "; ".join("%s: %s" % (k, v) for k, v in wiersz.items()
                          if k and isinstance(v, str) and v.strip()
                          and not re.search(r"reviewed|reading_state|pdf_url|priority", k))
        if len(tresc) > 60 and not _pomijane(tresc) and not _wstrzykniecie(tresc):
            wynik.append({"p": sciezka, "h": "literature catalogue", "t": tresc[:DLUGOSC_FRAGMENTU]})
    return wynik


def zbuduj(archiwum: bytes, sha: str, teraz: datetime) -> dict:
    """Indeks z archiwum .tar.gz. Czytamy z pamieci, niczego nie rozpakowujemy na dysk."""
    fragmenty, readme, pakiety = [], "", []
    with tarfile.open(fileobj=io.BytesIO(archiwum), mode="r:gz") as tar:
        for wpis in tar:
            if not wpis.isfile() or wpis.size > MAKS_PLIK or "/" not in wpis.name:
                continue
            sciezka = wpis.name.split("/", 1)[1]
            if not sciezka.endswith((".md", ".csv")):
                continue
            ranga = 0 if sciezka == "README.md" else _ranga_pliku(sciezka)
            if ranga is None:
                continue
            tekst = tar.extractfile(wpis).read().decode("utf-8", "replace")
            if sciezka == "README.md":
                readme = tekst
                continue
            czesci = _z_csv(sciezka, tekst) if sciezka.endswith(".csv") else potnij(sciezka, tekst)
            for c in czesci:
                c["r"] = ranga
            if czesci:
                pakiety.append(sciezka)
            fragmenty.extend(czesci)
    if not readme.strip():
        raise ValueError("archiwum bez README.md")
    # README idzie do promptu W CALOSCI, wiec filtr dziala na nim po liniach.
    readme = "\n".join(l for l in readme.split("\n") if not _pomijane(l))
    return {"repo": config.BADANIA_REPO, "sha": sha, "sprawdzone": teraz.isoformat(),
            "zasady": _odcisk_zasad(), "readme": readme, "pliki": sorted(pakiety),
            "fragmenty": fragmenty}


def _odcisk_zasad() -> str:
    """Zmiana wyboru plikow albo filtra w presecie wymaga nowego indeksu."""
    return hashlib.sha256(json.dumps([config.BADANIA_REPO, list(config.BADANIA_PLIKI),
                                      list(config.BADANIA_POMIJAJ), DLUGOSC_FRAGMENTU]
                                     ).encode()).hexdigest()[:16]


_PAMIEC: dict = {}


def _wczytaj() -> dict:
    try:
        with gzip.open(_katalog() / "indeks.json.gz", "rt", encoding="utf-8") as plik:
            dane = json.load(plik)
        # INDEKS INNEGO REPO ALBO INNYCH ZASAD FILTRA NIE WCHODZI DO ODPOWIEDZI.
        return dane if dane.get("zasady") == _odcisk_zasad() else {}
    except (OSError, ValueError, AttributeError, EOFError):
        return {}


def _zapisz_indeks(dane: dict) -> None:
    _katalog().mkdir(parents=True, exist_ok=True)
    tymczasowy = _katalog() / "indeks.json.gz.tmp"
    with gzip.open(tymczasowy, "wt", encoding="utf-8") as plik:
        # Klucze z podkreslnikiem to policzona w pamieci statystyka szukania.
        json.dump({k: v for k, v in dane.items() if not k.startswith("_")}, plik,
                  ensure_ascii=False)
    tymczasowy.replace(_katalog() / "indeks.json.gz")


def baza(teraz: datetime | None = None, wymus: bool = False) -> dict:
    """Indeks repo, odswiezony najwyzej raz na `SWIEZOSC_H`.

    GITHUB, KTORY NIE ODPOWIADA, NIE ODBIERA WIEDZY: zostaje ostatni indeks.
    Bez zadnego indeksu oddaje `{}` i rozmowa idzie tak, jak szla bez modulu.
    """
    if not wlaczone():
        return {}
    teraz = teraz or _teraz()
    klucz = (config.BADANIA_REPO, str(_katalog()), _odcisk_zasad())
    dane = _PAMIEC.get(klucz) or _wczytaj()
    try:
        wiek = teraz - datetime.fromisoformat(dane["sprawdzone"])
        swieze = wiek < timedelta(hours=SWIEZOSC_H)
    except (KeyError, ValueError, TypeError):
        swieze = False
    if dane and swieze and not wymus:
        _PAMIEC[klucz] = dane
        return dane
    try:
        sha = str(_api("commits/HEAD")["sha"])
        if dane and dane.get("sha") == sha:
            dane["sprawdzone"] = teraz.isoformat()
        else:
            archiwum = _get("https://codeload.github.com/%s/tar.gz/%s"
                            % (config.BADANIA_REPO, sha), MAKS_ARCHIWUM)
            dane = zbuduj(archiwum, sha, teraz)
            print("  [badania] indeks repo: %d dokumentow, %d fragmentow (%s)"
                  % (len(dane["pliki"]), len(dane["fragmenty"]), sha[:7]), flush=True)
        _zapisz_indeks(dane)
    except Exception as exc:                                     # noqa: BLE001
        print("  [badania] GitHub nie odpowiedzial (%s: %s) — %s"
              % (type(exc).__name__, str(exc)[:80],
                 "uzywam ostatniego indeksu" if dane else "brak danych"), flush=True)
    if dane:
        _PAMIEC[klucz] = dane
    return dane


# --- szukanie --------------------------------------------------------------

def slowa(tekst: str) -> list[str]:
    wynik = []
    for s in re.findall(r"[a-z0-9]+(?:\.[0-9]+)?", str(tekst or "").lower()):
        if len(s) < 2 or s in _STOP:
            continue
        if len(s) > 4 and s.endswith("s") and not s.endswith("ss"):
            s = s[:-1]
        wynik.append(s)
    return wynik


def szukaj(dane: dict, pytanie: str, tlo: str = "", ile: int = ILE_FRAGMENTOW) -> list[dict]:
    """BM25 po fragmentach. Slowa pytania waza wiecej niz slowa wpisu, pod ktorym stoi."""
    fragmenty = dane.get("fragmenty") or []
    if not fragmenty:
        return []
    if "_tf" not in dane:
        dane["_tf"] = []
        dane["_df"] = {}
        for f in fragmenty:
            licznik: dict[str, int] = {}
            # Naglowek i sciezka licza sie podwojnie: mowia, O CZYM jest fragment.
            for s in slowa(f["t"]) + slowa(f["h"] + " " + re.sub(r"[/_.-]", " ", f["p"])) * 2:
                licznik[s] = licznik.get(s, 0) + 1
            dane["_tf"].append((licznik, sum(licznik.values())))
            for s in licznik:
                dane["_df"][s] = dane["_df"].get(s, 0) + 1
    waga: dict[str, float] = {}
    for s in slowa(tlo)[:120]:
        waga[s] = 0.35
    for s in slowa(pytanie)[:200]:
        waga[s] = 1.0
    n = len(fragmenty)
    srednia = sum(d for _, d in dane["_tf"]) / n
    rang = max(1, len(getattr(config, "BADANIA_PLIKI", ()) or ()))
    punkty = []
    for i, (licznik, dlugosc) in enumerate(dane["_tf"]):
        suma = 0.0
        for s, w in waga.items():
            tf = licznik.get(s)
            if tf:
                df = dane["_df"][s]
                suma += w * math.log(1 + (n - df + 0.5) / (df + 0.5)) * tf * 2.2 / (
                    tf + 1.2 * (0.25 + 0.75 * dlugosc / srednia))
        if suma > 0:
            # Pierwszy wzorzec presetu 1,4x, ostatni 0,8x.
            punkty.append((suma * (1.4 - 0.6 * fragmenty[i].get("r", 0) / rang), i))
    punkty.sort(key=lambda x: (-x[0], x[1]))
    wynik, z_pliku = [], {}
    for _, i in punkty:
        f = fragmenty[i]
        # Najwyzej dwa fragmenty z jednego dokumentu, zeby jeden dlugi raport
        # nie zajal calego miejsca.
        if z_pliku.get(f["p"], 0) >= 2:
            continue
        z_pliku[f["p"]] = z_pliku.get(f["p"], 0) + 1
        wynik.append({"document": f["p"], "section": f["h"], "text": f["t"]})
        if len(wynik) >= ile:
            break
    return wynik


# --- rozpoznanie tematu ----------------------------------------------------

def _ile(slowo: str, tekst: str) -> int:
    return len(re.findall(r"(?<![a-z0-9])" + re.escape(slowo.strip().lower()) + r"(?:s|es)?(?![a-z0-9])",
                          tekst))


def _ma_znak(tekst: str, prog: int = 1) -> bool:
    """Czy tekst dotyczy badan. „a + b" znaczy: oba slowa, pierwsze co najmniej `prog` razy."""
    tekst = str(tekst or "").lower()
    for znak in getattr(config, "BADANIA_ZNAKI", ()) or ():
        czesci = [c for c in str(znak).split("+") if c.strip()]
        if czesci and _ile(czesci[0], tekst) >= prog and all(_ile(c, tekst) for c in czesci[1:]):
            return True
    return False


def _nasz_wpis(tekst: str) -> bool:
    """Czy to nasz wpis o badaniach. Substack oddaje 400 znakow, wiec link z konca ginie."""
    tekst = " ".join(str(tekst or "").split())
    if not tekst:
        return False
    if config.BADANIA_REPO.lower() in tekst.lower():
        return True
    return any(len(n.get("tekst") or "") > 60
               and " ".join(n["tekst"].split())[:80] == tekst[:80]
               for n in stan().get("notki") or [] if isinstance(n, dict))


def temat_rozmowy(tekst: str, nad: str = "") -> bool:
    """Komentarz, ktory ktos zostawil u nas: czy rozmowa jest o naszych badaniach."""
    if not wlaczone():
        return False
    return _nasz_wpis(nad) or config.BADANIA_REPO.lower() in str(tekst).lower() or _ma_znak(tekst)


def pytanie_o_badania(k: dict) -> bool:
    """Wpis z listy oczekujacych: pytanie albo zarzut dotyczacy badan. Zawsze odpisujemy."""
    tekst = str(k.get("tekst") or "")
    nad = str(k.get("pod_czym") or "")
    if not temat_rozmowy(tekst, nad):
        return False
    return len(re.findall(r"[^\W\d_]+", tekst)) >= 4 and (
        "?" in tekst or bool(re.match(r"\s*(how|what|why|which|who|where|when|is|are|do|does|did|can|"
                                      r"could|have|has|tell|explain|show)\b", tekst, re.I)))


def linkow_dzis(teraz: datetime | None = None) -> int:
    """Ile dzis naszych komentarzy u obcych ma juz link do repo — z dziennika."""
    import browser
    dzis = (teraz or _teraz()).strftime("%Y-%m-%d")
    try:
        linie = browser.DZIENNIK.read_text(encoding="utf-8").splitlines()[-600:]
    except OSError:
        return 0
    ile = 0
    for linia in linie:
        try:
            w = json.loads(linia)
        except ValueError:
            continue
        if (isinstance(w, dict) and w.get("rodzaj") == "komentarz" and w.get("udane")
                and str(w.get("kiedy") or "").startswith(dzis)
                and config.BADANIA_REPO.lower() in str(w.get("tekst") or "").lower()):
            ile += 1
    return ile


def dla_rozmowy(kind: str, material: dict) -> dict | None:
    """Material o badaniach dla tej odpowiedzi albo `None`, gdy rozmowa jest o czym innym."""
    if not wlaczone() or kind not in ("reply", "comment"):
        return None
    tekst = " ".join(str(material.get(k) or "") for k in ("title", "text", "tekst", "body"))
    nad = str(material.get("parent_post") or material.get("under") or "")
    if kind == "reply":
        if not temat_rozmowy(tekst, nad):
            return None
    else:
        # U OBCYCH PROG JEST WYZSZY: temat w tytule albo co najmniej dwa razy
        # w tekscie — ta sama miara co `personality.o_nas`.
        if not (_ma_znak(material.get("title") or "") or _ma_znak(tekst, 2)):
            return None
        if linkow_dzis() >= MAKS_LINKOW_U_OBCYCH:
            return None
    dane = baza()
    if not dane:
        return None
    return {"about": config.BADANIA_OPIS,
            "current_results": czysc_md(dane["readme"])[:MAKS_README],
            "matching_passages": szukaj(dane, tekst, nad)}


# --- polecenia i sprawdzenie ----------------------------------------------

def polecenie_rozmowy(kind: str) -> str:
    return (
        "context.research_project is YOUR OWN open research project: what it is (about), its "
        "public front page with every current result (current_results), and passages from its "
        "documents that match this conversation (matching_passages). You have read it and you "
        "know it. current_results wins over an older passage when they differ; passages about "
        "earlier research lines are background, not current evidence.\n"
        + ("If this person asks about the project, its results, how it was done or how to join, "
           "ANSWER THE QUESTION from this material, concretely: the finding, the number that "
           "matters, what it was measured on. Never say you do not know, are not sure or cannot "
           "tell when the material holds the answer. If the exact thing was never tested, say "
           "that we have not tested it and give the closest thing we did measure. "
           if kind == "reply" else
           "Use it only if one measured result genuinely adds something to what this author "
           "wrote; then say it in a sentence or two, as somebody who works on the same problem, "
           "not as an advert. Otherwise comment as usual and leave the project out. ")
        + "Say plainly that it is our project when you bring it up; you did not run the "
        "experiments by hand, so do not invent scenes of doing so. Explain jargon in ordinary "
        "words. Every number must be in the material, with the meaning it has there: an "
        "inconclusive or equivalent result is not a win and not a proof. Each study has its own "
        "model, games and numbers: never put numbers from two studies into one sentence, and "
        "prefer the published differences in percentage points to raw solve rates. Describe a "
        "study by what it did, not by its code name. One or two "
        "numbers are plenty. Two to five sentences, under " + str(MAKS_SLOW_ROZMOWY[kind] - 20)
        + " words; the rest is in the repository. Do not write any URL: "
        "the program adds the project link on its own line. If the person is only being "
        "friendly or joking, just talk to them.\n"
        'Add to the JSON: "research_used": true if your text says anything about the project or '
        "its results, otherwise false.\n")


_NIE_WIEM = re.compile(
    r"\bI(?:'m| am)? (?:\w+ ){0,2}(?:don't|do not|can't|cannot|couldn't|could not|wouldn't|haven't|have not|not)"
    r" (?:\w+ ){0,2}(?:know|sure|tell|say|certain|have (?:the|that|any|those|enough)|seen|got)\b"
    r"|\bno (?:idea|clue)\b|\bbeats me\b|\bnot (?:sure|certain)\b|\byou'd have to ask\b"
    r"|\bI have no (?:data|numbers|information|details)\b", re.I)
_ODSETEK = re.compile(r"(?<![\d.])(?!95)\d+(?:\.\d+)?\s?(?:%|percent\b)(?!\s*(?:points?|interval|CI\b))", re.I)
_PEWNOSC = re.compile(r"\b(?:proves?|proven|proof|guarantees?d?)\b", re.I)
_O_PROJEKCIE = re.compile(
    r"\bour (?:own )?(?:research|project|repo|study|studies|experiments?|results?|data|tests?|runs?|numbers)\b"
    r"|\bwe(?:'ve| have)? (?:tested|measured|ran|found|compared|tried)\b|\bgithub\b|\bplacebo\b", re.I)


def liczby(tekst: str) -> set[str]:
    tekst = re.sub(r"(?<=\d),(?=\d{3}\b)", "", str(tekst or "").replace("−", "-"))
    return {("%g" % float(x)) for x in re.findall(r"\d+(?:\.\d+)?", tekst)}


def liczby_spoza(tekst: str, zrodlo: str) -> list[str]:
    """Liczby z tekstu, ktorych nie ma w materiale. Ulamek 0.25 pokrywa tez „25 points"."""
    znane = set()
    for x in liczby(zrodlo):
        v = float(x)
        for w in (v, round(v), round(v, 1)) + ((v * 100, round(v * 100)) if v <= 1 else ()):
            znane.add("%g" % round(w, 4))
    return sorted(x for x in liczby(tekst) if x not in znane and float(x) > 2)


def uwagi_do_rozmowy(tekst: str, kind: str, material: dict, badania: dict) -> list[str]:
    """Co w gotowej odpowiedzi jest zle — sprawdza kod, nie drugi model."""
    uwagi = []
    if kind == "reply" and _NIE_WIEM.search(tekst.replace("’", "'")):
        uwagi.append("You said you do not know or are not sure. You have the project's data in "
                     "context.research_project. Answer from it; if the exact thing was not "
                     "tested, say we have not tested it and give the closest measured result.")
    obce = liczby_spoza(tekst, json.dumps([badania, material], ensure_ascii=False))
    if obce:
        uwagi.append("These numbers are not in the material: %s. Remove them or use the real "
                     "ones." % ", ".join(obce))
    if _ODSETEK.search(tekst) and not re.search(r"rate|percent|%|how (?:many|often)",
                                                str(material.get("text") or ""), re.I):
        # ZLAPANE W PROBIE: „+22.3 points — placebo solved 24.0%, walkthroughs
        # 47.3%". Roznica byla z jednego badania, odsetki z drugiego; kazda
        # liczba stala w materiale, a zdanie bylo nieprawdziwe.
        uwagi.append("Use the published difference in percentage points, not raw solve rates.")
    ile = len(tekst.split())
    if ile > MAKS_SLOW_ROZMOWY[kind]:
        uwagi.append("It has %d words. Say the one thing that answers this person in under %d; "
                     "the repository link carries the rest." % (ile, MAKS_SLOW_ROZMOWY[kind] - 20))
    if _PEWNOSC.search(tekst) and _O_PROJEKCIE.search(tekst):
        uwagi.append("Measured results do not prove or guarantee anything. Say what was measured.")
    return uwagi


SPRAWDZ_SYSTEM = (
    "You compare a short social post with the research material it is based on. You do not judge "
    "style. Return only JSON.")


def zarzuty(conn, run_id, tekst: str, material: dict) -> list[str]:
    """Zdania o projekcie, ktorych material nie potwierdza. Awaria sprawdzenia = brak zarzutow.

    Po co, skoro liczby sprawdza kod: w probie 13.12.2026 kazda liczba byla
    prawdziwa, a notka twierdzila, ze pary wynikow „nikt jeszcze nie obejrzal"
    (README linkuje ukonczone sprawdzenie) i ze ktos z zewnatrz „odtworzyl
    przebieg" (odtworzono samo wyszukiwanie). Tego regex nie zobaczy.
    """
    import llm
    polecenie = (
        "Find statements in POST about the research project that MATERIAL contradicts, or that "
        "state a checkable fact about the project which MATERIAL does not support: what was "
        "tested, compared, reproduced, finished or never done, by whom, on what, with what "
        "result, and numbers attached to the wrong study or meaning. IGNORE opinions, jokes, "
        "exaggerated comparisons, advice, questions, plain-language paraphrases that keep the "
        "meaning, guesses presented as guesses, and everything not about the project. Most posts "
        'are fine; then return an empty list. JSON: {"problems":[{"quote":"exact words from '
        'POST","why":"what MATERIAL says instead"}]}\n\nPOST:\n' + tekst
        + "\n\nMATERIAL:\n" + json.dumps(material, ensure_ascii=False))
    try:
        dane = llm.parse_json(llm.call("review", SPRAWDZ_SYSTEM, polecenie, conn=conn,
                                       run_id=run_id, web_search=False, max_tokens=4000,
                                       thinking=True))
        lista = dane.get("problems") or []
    except Exception as exc:                                     # noqa: BLE001
        print("  [badania] porownanie z materialem nie wyszlo (%s)" % type(exc).__name__, flush=True)
        return []
    prosty = " ".join(tekst.split()).lower()
    return ["Not supported by the material: \"%s\" — %s" % (str(z.get("quote"))[:160],
                                                          str(z.get("why"))[:240])
            for z in lista if isinstance(z, dict)
            # Zarzut do zdania, ktorego w tekscie nie ma, jest pomylka sprawdzajacego.
            and " ".join(str(z.get("quote") or "").split()).lower().strip(" .\"'") in prosty
            and z.get("quote")][:4]


def mowi_o_projekcie(tekst: str, deklaracja, material: dict | None = None) -> bool:
    """Czy pod ta odpowiedzia ma stanac link. Kazde zdanie o projekcie go dostaje.

    JEDEN WYJATEK: krotka uprzejmosc („haha love this") pod nasza notka, ktora
    link juz ma. Link doklejony do zartu wyglada jak automat.
    """
    material = material or {}
    tekst_osoby = str(material.get("text") or "")
    if (_nasz_wpis(material.get("parent_post") or "") and "?" not in tekst_osoby
            and len(tekst_osoby.split()) <= 6):
        return False
    return deklaracja is True or bool(_O_PROJEKCIE.search(tekst))


def z_linkiem(tekst: str) -> str:
    """ADRES DOKLEJA KOD — zawsze ten sam, pelny i w osobnej ostatniej linii."""
    tekst = re.sub(r"\(?(?:https?://)?(?:www\.)?github\.com/[^\s)]*\)?", "", str(tekst or ""), flags=re.I)
    tekst = re.sub(r"[ \t]+([.,;!?])", r"\1", re.sub(r"[ \t]{2,}", " ", tekst))
    return re.sub(r"\n{3,}", "\n\n", tekst).strip() + "\n\n" + adres()


# --- notka tygodniowa ------------------------------------------------------

_DNI = ("Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun")


def termin(teraz: datetime) -> str:
    """Ostatni dzien notki, ktory juz nastapil — wypadniety przebieg nie gubi tygodnia."""
    dzien = _DNI.index(config.BADANIA_DZIEN_NOTKI)
    return (teraz.date() - timedelta(days=(teraz.weekday() - dzien) % 7)).isoformat()


def nalezna(teraz: datetime, dane_stanu: dict) -> tuple[bool, str]:
    if not wlaczone() or not getattr(config, "BADANIA_DZIEN_NOTKI", ""):
        return False, "notka o badaniach wylaczona"
    kiedy = termin(teraz)
    ostatnie = [str(n.get("kiedy") or "")[:10] for n in dane_stanu.get("notki") or []
                if isinstance(n, dict)]
    if ostatnie and max(ostatnie) >= kiedy:
        return False, "notka za termin %s juz poszla" % kiedy
    if int((dane_stanu.get("proby") or {}).get(kiedy, 0)) >= PROBY_NOTKI:
        return False, "wyczerpane proby w tym tygodniu"
    return True, kiedy


def watki(readme: str) -> list[dict]:
    """Wiersze tabel i punkty list z sekcji README wskazanych w presecie — kandydaci na notke."""
    wynik = []
    for sekcja in getattr(config, "BADANIA_SEKCJE_NOTKI", ()) or ():
        m = re.search(r"^#{2,4}\s+" + re.escape(sekcja) + r"\s*$(.*?)(?=^#{1,4}\s|\Z)",
                      readme, re.M | re.S)
        if not m:
            continue
        linie = m.group(1).split("\n")
        for i, linia in enumerate(linie):
            linia = linia.strip()
            tabela = linia.startswith("|") and not re.fullmatch(r"[|\s:-]+", linia) and not (
                i + 1 < len(linie) and re.fullmatch(r"[|\s:-]+", linie[i + 1].strip() or "x"))
            if not (tabela or re.match(r"[-*]\s+", linia)):
                continue
            tresc = czysc_md(linia.strip("|").replace("|", " — ") if tabela else linia[2:]).strip()
            if len(tresc) < 60:
                continue
            link = re.search(r"\]\((?!https?:)([^)#]+)", linia)
            wynik.append({"sekcja": sekcja, "tresc": tresc,
                          "dokument": link.group(1) if link else "",
                          "klucz": hashlib.sha256(re.sub(r"\W+", " ", tresc.lower())[:90]
                                                  .encode()).hexdigest()[:12]})
    return wynik


def wybierz_watek(lista: list[dict], dane_stanu: dict) -> dict | None:
    """Nowy wiersz README, potem nieopisany z sekcji najdawniej uzytej, na koncu najstarszy."""
    if not lista:
        return None
    historia = [n for n in dane_stanu.get("notki") or [] if isinstance(n, dict)]
    uzyte = {n.get("klucz"): i for i, n in enumerate(historia)}
    wolne = [w for w in lista if w["klucz"] not in uzyte]
    znane = set(dane_stanu.get("znane") or [])
    nowe = [w for w in wolne if znane and w["klucz"] not in znane]
    if nowe:
        return nowe[0]
    if not wolne:
        return min(lista, key=lambda w: uzyte[w["klucz"]])
    ostatnio = {n.get("sekcja"): i for i, n in enumerate(historia)}
    return min(wolne, key=lambda w: (ostatnio.get(w["sekcja"], -1), lista.index(w)))


def nowosci(od: str, do: str) -> list[str]:
    """Pierwsze linie commitow od poprzedniej notki, bez scalen i bez pomijanych tematow."""
    try:
        dane = _api("compare/%s...%s" % (od, do))["commits"] if od and od != do else (
            [] if od else _api("commits?per_page=40"))
    except Exception as exc:                                     # noqa: BLE001
        print("  [badania] bez listy nowosci (%s)" % type(exc).__name__, flush=True)
        return []
    wynik = []
    for c in reversed(dane) if od else dane:
        linia = str(((c or {}).get("commit") or {}).get("message") or "").split("\n")[0].strip()
        if (linia and not re.match(r"merge\b|bump\b|revert\b|chore|ci\b", linia, re.I)
                and not _pomijane(linia) and not _obcy_jezyk(linia)
                and not _wstrzykniecie(linia) and linia not in wynik):
            wynik.append(linia[:160])
    return wynik[:15]


def material_notki(dane: dict, dane_stanu: dict) -> dict | None:
    lista = watki(dane["readme"])
    watek = wybierz_watek(lista, dane_stanu)
    if not watek:
        return None
    dokument = [f["t"] for f in dane["fragmenty"] if f["p"] == watek["dokument"]][:4]
    poprzednie = [n for n in dane_stanu.get("notki") or [] if isinstance(n, dict)]
    od = str(poprzednie[-1].get("sha") or "") if poprzednie else ""
    return {"watek": watek, "sha": dane["sha"], "znane": [w["klucz"] for w in lista],
            "readme": czysc_md(dane["readme"])[:MAKS_README], "prompt": {
        "about": config.BADANIA_OPIS,
        "todays_subject": {"kind": watek["sekcja"], "text": watek["tresc"]},
        "its_document": dokument,
        "new_in_the_project_since_your_last_note": nowosci(od, dane["sha"]),
        "what_the_project_is": czysc_md(dane["readme"])[:1800],
        "your_earlier_notes_about_it": [str(n.get("tekst") or "")[:400] for n in poprzednie][-3:]}}


KSZTALT_NOTKI = (
    "SHAPE: four to six short paragraphs separated by real line breaks, seventy to a hundred and "
    "ten words in total, each readable on a phone.\n"
    "  1. WHAT WE ASKED OR TRIED, so plainly that somebody who has never heard of agent memory "
    "can picture it: an AI agent, a job it had to do, and what we let it remember.\n"
    "  2. WHAT CAME OUT, with the one number that matters and what it was compared with.\n"
    "  3. WHAT YOU MAKE OF IT, with your usual nerve: what surprised you, who should be "
    "embarrassed, what a person who uses these tools can take from it.\n"
    "  4. THE DOOR: it is open, the data is public, and what a reader can go and check or do.\n")
POLECENIE_NOTKI = (
    "material.badania is YOUR OWN open research project. This weekly Note tells people about it "
    "and sends them to its public repository; it is the one Note where naming your own project "
    "is the point. Build it on material.badania.todays_subject: one finding or one open question, "
    "and nothing else. Describe the job in ordinary words (a bot hunting for a mug to cool) and "
    "never use study code names, condition names or 'placebo' without saying what it was: the "
    "same amount of useless text. If something in new_in_the_project_since_your_last_note is "
    "worth a stranger's time, you may open with it; most commits are housekeeping and are not. "
    "Say clearly that it is our project (we, our) and that it is about memory for AI agents. "
    "If the result was inconclusive, small or a flop, say so and enjoy it; that is why people "
    "will trust the others. At most two numbers, both from the same study, each exactly as in the "
    "material, inside a full sentence that says what was counted ('solved 16.9 percentage points "
    "more of the games'); a difference stays a difference in percentage points. When somebody "
    "checked something, say exactly what they checked, and never claim that nobody has looked. "
    "Nothing here proves or guarantees anything. For an open question, say what would settle it "
    "and that anyone can pick it up, without a deadline or a promise. You read the results; you "
    "did not run the experiments, so do not stage scenes of doing it. "
    "Do not repeat your_earlier_notes_about_it. Do not write any URL: the program puts the "
    "repository link on its own last line.\n")


def uwagi_do_notki(tekst: str, material: dict) -> list[str]:
    uwagi = []
    ile = len(tekst.split())
    if not SLOW_NOTKI[0] <= ile <= SLOW_NOTKI[1]:
        uwagi.append("It has %d words; write %d to %d." % ((ile,) + SLOW_NOTKI))
    if not re.search(r"\b(?:we|we're|we've|our|us)\b", tekst.replace("’", "'"), re.I):
        uwagi.append("Say that it is our own project (we, our).")
    if not (re.search(r"\b(?:agents?|bots?|AI)\b", tekst) and re.search(
            r"\bmemor|\bremember|\b(?:past|earlier|previous|old|similar) (?:jobs?|tasks?|runs?|games?|walkthroughs?|examples?)",
            tekst, re.I)):
        uwagi.append("A stranger cannot tell this is about what AI agents remember from earlier "
                     "jobs. Say it plainly in the first paragraph.")
    if _PEWNOSC.search(tekst):
        uwagi.append("Measured results do not prove or guarantee anything. Say what was measured.")
    obce = liczby_spoza(tekst, json.dumps(material, ensure_ascii=False))
    if obce:
        uwagi.append("These numbers are not in the material: %s." % ", ".join(obce))
    if _pomijane(tekst):
        uwagi.append("Stay on material.badania.todays_subject.")
    return uwagi


def napisz_notke(conn, run_id, material: dict) -> dict:
    """Notka w glosie persony; kod sprawdza i najwyzej trzy razy oddaje do poprawki.

    PADNIETY PISARZ NOTEK NIE ZABIERA TYGODNIA: gdy jego dostawca odmawia (brak
    srodkow, awaria), notke pisze model od odpowiedzi — juz skonfigurowany
    w tym samym presecie, zadnego nowego modelu.
    """
    import call_runtime
    import llm
    import personality
    uwagi: list[str] = []
    rola = None
    tresc = {"badania": material["prompt"], "theme": "your own research project",
             "choice": "One finding or one open question, your way."}
    for proba in range(4):
        try:
            wynik = personality.short_form(conn, run_id, "note", tresc, uwagi=uwagi, rola=rola)
        except (llm.BudgetExceeded, llm.PreflightFailed, call_runtime.DeadlineExceeded):
            raise
        except Exception as exc:                                 # noqa: BLE001
            if rola:
                raise
            print("  [badania] pisarz notek nie odpowiedzial (%s: %s) — pisze model od odpowiedzi"
                  % (type(exc).__name__, str(exc)[:90]), flush=True)
            rola = "reply"
            wynik = personality.short_form(conn, run_id, "note", tresc, uwagi=uwagi, rola=rola)
        tekst = str(wynik.get("text") or "")
        if not tekst:
            uwagi = ["The previous answer was empty or invalid. Write the Note, without any URL."]
            continue
        uwagi = uwagi_do_notki(tekst, material["prompt"]) or zarzuty(
            conn, run_id, tekst, {**material["prompt"], "front_page": material["readme"]})
        if not uwagi:
            return {**wynik, "text": z_linkiem(tekst)}
        print("  [badania] poprawka %d: %s" % (proba + 1, " | ".join(uwagi)[:200]), flush=True)
    return {}


def przygotuj_notke(conn, run_id) -> tuple[dict, dict]:
    """(notka w ksztalcie `personality.notes`, material) albo dwa puste slowniki."""
    dane = baza(wymus=True)
    material = material_notki(dane, stan()) if dane else None
    if not material:
        print("  [badania] nie ma materialu na notke", flush=True)
        return {}, {}
    wynik = napisz_notke(conn, run_id, material)
    if not wynik:
        return {}, material
    kandydat = {**wynik, "note": wynik["text"], "safe_to_post": True, "length_ok": True}
    return {"type": "badania", "forma": "persona", "candidates": [kandydat],
            "personality": {"theme": "wlasne badania", "rubryka": "badania",
                            "badania": material["watek"]["klucz"]}}, material


def zapisz_probe(teraz: datetime) -> None:
    dane = stan()
    kiedy = termin(teraz)
    proby = dane.setdefault("proby", {})
    proby[kiedy] = int(proby.get(kiedy, 0)) + 1
    dane["proby"] = dict(sorted(proby.items())[-4:])
    zapisz_stan(dane)


def zapisz_publikacje(material: dict, tekst: str, wynik: dict, teraz: datetime) -> None:
    dane = stan()
    dane.setdefault("notki", []).append({
        "kiedy": teraz.isoformat(timespec="seconds"), "klucz": material["watek"]["klucz"],
        "sekcja": material["watek"]["sekcja"], "sha": material["sha"], "tekst": tekst,
        "id": wynik.get("id")})
    dane["notki"] = dane["notki"][-60:]
    # Wiersz README, ktorego tu nie ma, jest przy nastepnej notce nowoscia.
    dane["znane"] = material["znane"]
    zapisz_stan(dane)


def main(argv: list[str]) -> int:
    """Proba: pisze naprawde (platne), nie publikuje i nie zmienia stanu notek."""
    import db
    if not wlaczone():
        print("badania.repo w presecie jest puste — modul wylaczony")
        return 1
    co = argv[0] if argv else ""
    if co == "odswiez":
        dane = baza(wymus=True)
        print("dokumenty: %d, fragmenty: %d, %s" % (len(dane.get("pliki", [])),
                                                    len(dane.get("fragmenty", [])), dane.get("sha")))
        return 0 if dane else 1
    if co not in ("notka", "pytanie"):
        print(__doc__)
        return 2
    import personality
    conn = db.connect()
    run_id = db.start_run(conn, "badania-proba")
    try:
        if co == "notka":
            with db.kanal("notka"):
                notka, _ = przygotuj_notke(conn, run_id)
            print(notka["candidates"][0]["note"] if notka else "(notka nie powstala)")
        else:
            with db.kanal("odpowiedz"):
                wynik = personality.interaction(conn, run_id, "reply", {
                    "text": argv[1], "author": "Reader", "url": "note/c-0",
                    "parent_post": argv[2] if len(argv) > 2 else ""})
            print((wynik["candidates"] or [{"reply": "(bez odpowiedzi)"}])[0]["reply"])
    finally:
        db.finish_run(conn, run_id, "DRY_RUN", "badania-proba")
    return 0


if __name__ == "__main__":
    import sys
    sys.exit(main(sys.argv[1:]))
