# -*- coding: utf-8 -*-
"""Odpowiedz pod artykulem trafia w TEN komentarz i naprawde sie WYSYLA.

## Co bylo zepsute

Od 3 do 13 grudnia 2026 nie wyszla ani jedna odpowiedz pod artykulem, ponad
sto prob. Dziennik mowil dwie rzeczy: „klikniete, ale odpowiedzi nie widac"
albo „nie znalazlem przycisku odpowiedzi przy ...". Obie odczytane ze strony:

  1. Po otwarciu pola stoi kilka przyciskow „Reply". Ten przy komentarzu
     (`aria-label="Reply"`) OTWIERA pole, ten obok „Cancel" (`type=submit`,
     bez etykiety) WYSYLA. Kod bral pierwszy z gory, czyli otwierajacy.
  2. Artykul pokazuje dwa najnowsze komentarze, reszta stoi za odnosnikiem
     „3 more comments...". Kogo nie bylo widac, ten nie dostawal odpowiedzi.

Test nie czyta zrodla. Buduje miniature ukladu strony z 14 grudnia 2026
i sprawdza, CO zostalo wyslane i POD KTORYM komentarzem.

BEZ PYTESTA, bez sieci, bez przegladarki. Uruchamiac z korzenia repo:
    PYTHONIOENCODING=utf-8 python agent-v2/tests/test_odpowiedz_wysyla_sie.py
"""
import pathlib
import re
import sys
import tempfile

sys.path.insert(0, "agent-v2")
import browser   # noqa: E402

zdane = oblane = 0


def sprawdz(nazwa, warunek, szczegol=""):
    global zdane, oblane
    if warunek:
        zdane += 1
        print("  OK    %s" % nazwa)
    else:
        oblane += 1
        print("  BLAD  %s   %s" % (nazwa, szczegol))


# --- MINIATURA STRONY --------------------------------------------------------

class Wezel:
    def __init__(self, tag, dzieci=(), tekst="", klik=None, **atr):
        self.tag, self.tekst, self.klik, self.atr = tag, tekst, klik, atr
        self.rodzic, self.dzieci, self.value = None, [], ""
        for d in dzieci:
            self.dodaj(d)

    def dodaj(self, d):
        d.rodzic = self
        self.dzieci.append(d)
        return d

    def wszystkie(self):
        for d in self.dzieci:
            yield d
            yield from d.wszystkie()

    @property
    def nazwa(self):
        return self.atr.get("aria_label") or self.tekst


SELEKTORY = {
    ".tiptap[contenteditable='true']": lambda n: "tiptap" in n.atr,
    "[contenteditable='true']": lambda n: "tiptap" in n.atr,
    "textarea": lambda n: n.tag == "textarea",
    "button[type='submit']": lambda n: n.tag == "button" and n.atr.get("typ") == "submit",
    "[id^='comment-']": lambda n: str(n.atr.get("id", "")).startswith("comment-"),
}


class Lokator:
    """Tyle z lokatora Playwrighta, ile wola ta sciezka — liczone NA ZYWO."""

    def __init__(self, strona, licz):
        self.strona, self.licz = strona, licz

    def count(self):
        return len(self.licz())

    def nth(self, i):
        return Lokator(self.strona, lambda: self.licz()[i:i + 1])

    @property
    def first(self):
        return self.nth(0)

    @property
    def last(self):
        return Lokator(self.strona, lambda: self.licz()[-1:])

    def _jeden(self):
        w = self.licz()
        if not w:
            raise RuntimeError("Timeout: brak elementu")
        return w[0]

    def is_visible(self):
        return bool(self.licz())

    def get_attribute(self, nazwa):
        return self._jeden().atr.get(nazwa.replace("-", "_"))

    def click(self, **k):
        n = self._jeden()
        if n.tag == "textarea" or "tiptap" in n.atr:
            self.strona.fokus = n
        self.strona.klikniete.append(n.nazwa)
        if n.klik:
            n.klik()

    def evaluate(self, skrypt, *a):
        return self._jeden().value

    def locator(self, sel):
        if sel.startswith("xpath=ancestor::form"):
            def licz():
                n = self._jeden().rodzic
                while n is not None and n.tag != "form":
                    n = n.rodzic
                return [n] if n is not None else []
            return Lokator(self.strona, licz)
        if sel.startswith("xpath="):
            ile = sel.count("..")

            def licz():
                n = self._jeden()
                for _ in range(ile):
                    n = n.rodzic if n is not None else None
                return [n] if n is not None else []
            return Lokator(self.strona, licz)
        return znajdz(self.strona, sel, self.licz)

    def get_by_role(self, rola, name=None, exact=False):
        return rola_w(self.strona, self.licz, rola, name, exact)

    def get_by_text(self, napis, exact=False):
        return Lokator(self.strona, lambda: [])


def znajdz(strona, sel, korzenie):
    if sel.startswith("#"):
        test = lambda n: n.atr.get("id") == sel[1:]                # noqa: E731
    elif sel.startswith("a.more-comments"):
        test = lambda n: n.atr.get("wiecej")                       # noqa: E731
    else:
        test = SELEKTORY[sel]
    return Lokator(strona, lambda: [n for k in korzenie() for n in k.wszystkie() if test(n)])


def rola_w(strona, korzenie, rola, name, exact):
    tag = {"button": "button", "link": "a"}[rola]

    def pasuje(n):
        if n.tag != tag:
            return False
        if hasattr(name, "search"):
            return bool(name.search(n.nazwa))
        return n.nazwa == name if exact else name.lower() in n.nazwa.lower()
    return Lokator(strona, lambda: [n for k in korzenie() for n in k.wszystkie() if pasuje(n)])


ARTYKUL = "https://your-handle.substack.com/p/nasz"


class Strona:
    """Artykul z komentarzami [(numer, autor, [odpowiedzi])], dwa widoczne."""

    def __init__(self, komentarze, widoczne=2, numeruje=True, ucieczka=False,
                 formularz=True, otwiera=True):
        self.komentarze, self.widoczne = komentarze, widoczne
        self.numeruje, self.ucieczka, self.formularz = numeruje, ucieczka, formularz
        self.otwiera = otwiera
        self.wyslane, self.klikniete, self.fokus = [], [], None
        self.url = ARTYKUL
        self.mouse = type("M", (), {"wheel": lambda s, *a: None})()
        self.keyboard = self
        self.zamknieta = False
        self.rysuj(widoczne)

    def ramka(self, nr, autor, dzieci=()):
        otwarte = []

        def otworz():
            if not self.otwiera:
                return
            if otwarte:                       # drugi klik ZAMYKA formularz
                cialo.dzieci.remove(otwarte.pop())
                return
            pole = Wezel("textarea")
            wyslij = Wezel("button", tekst="Reply", typ="submit",
                           klik=lambda: self.wyslane.append((nr, pole.value)))
            f = Wezel("form" if self.formularz else "div",
                      [pole, Wezel("button", tekst="Cancel"), wyslij])
            otwarte.append(cialo.dodaj(f))
        cialo = Wezel("div", [Wezel("a", tekst=autor),
                              Wezel("button", tekst="Reply", aria_label="Reply", klik=otworz)])
        srodek = [Wezel("div", id="comment-%s" % nr)] if self.numeruje else []
        srodek += [cialo, Wezel("div", [self.ramka(*d) for d in dzieci])]
        return Wezel("div", srodek)

    def rysuj(self, ile):
        nowy = Wezel("form", [Wezel("textarea"),
                              Wezel("button", tekst="Post", typ="submit",
                                    klik=lambda: self.wyslane.append(("NOWY", "")))])
        lista = [self.ramka(*k) for k in self.komentarze[:ile]]
        if ile < len(self.komentarze):
            lista.append(Wezel("a", tekst="%d more comments..." % (len(self.komentarze) - ile),
                               wiecej=True, klik=self.rozwin))
        self.korzen = Wezel("body", [nowy, Wezel("div", lista)])

    def rozwin(self):
        if self.ucieczka:
            self.url = "https://substack.com/@your-handle/note/p-1"
            self.korzen = Wezel("body")
        else:
            self.url = ARTYKUL + "/comments"
            self.rysuj(len(self.komentarze))

    # strona
    def goto(self, url, **k):
        self.url = url
        self.rysuj(self.widoczne)

    def locator(self, sel):
        return znajdz(self, sel, lambda: [self.korzen])

    def get_by_role(self, rola, name=None, exact=False):
        return rola_w(self, lambda: [self.korzen], rola, name, exact)

    def get_by_text(self, napis, exact=False):
        return Lokator(self, lambda: [])

    def evaluate(self, skrypt, *a):
        return -1

    def content(self):
        return "<html></html>"

    def wait_for_timeout(self, ms):
        pass

    def close(self):
        self.zamknieta = True

    # klawiatura
    def type(self, tekst, **k):
        self.fokus.value += tekst

    def press(self, klawisz):
        if klawisz in ("Delete", "Backspace"):
            self.fokus.value = ""


KAT = pathlib.Path(tempfile.mkdtemp(prefix="nia-odp-"))
dziennik = []
browser.config.DRY_RUN = False
browser.config.DATA_DIR = KAT
browser.DZIENNIK = KAT / "dziennik.jsonl"
browser.wymagaj_sesji = lambda: None
browser.wymagaj_wlasciwego_konta = lambda page: None
browser.naprawde_wyslac = lambda wyslij, co: wyslij
browser.dopisz_wynik = lambda rodzaj, wynik, **k: dziennik.append((rodzaj, dict(wynik), k))
browser.potwierdz_komentarz = lambda page, url, tekst: (
    777 if any(t == tekst for _, t in page.wyslane) else None)
TEKST = "We tested exactly that. The repository has the numbers."


def odpowiedz(strona, autor, nr, wyslij=True):
    nic = type("N", (), {"close": lambda s: None, "stop": lambda s: None})()
    browser.podlacz_sie = lambda: (nic, nic, type("K", (), {"new_page": lambda s: strona})())
    dziennik.clear()
    return browser.wystaw_odpowiedz_pod_artykulem(ARTYKUL, autor, TEKST, wyslij=wyslij,
                                                  nr_komentarza=nr)


PIEC = [(5, "Ewa", []), (4, "Jan", []), (3, "Ola", [(31, "Iza", [])]),
        (2, "Jan", []), (1, "Harish", [])]

print("=== 1. WIDOCZNY KOMENTARZ: ODPOWIEDZ SIE WYSYLA ===")
s = Strona(PIEC)
w = odpowiedz(s, "Ewa", 5)
sprawdz("wyslane raz, pod tym komentarzem, cala tresc", s.wyslane == [(5, TEKST)], s.wyslane)
sprawdz("potwierdzone numerem", w.get("wyslane") == 777, w)
sprawdz("lista nie jest rozwijana bez potrzeby", s.url == ARTYKUL, s.url)
sprawdz("wynik mowi, ktora droga", w.get("skad_przycisk") == "numer komentarza", w)

print("=== 2. KOMENTARZ ZA „MORE COMMENTS\" ===")
s = Strona(PIEC)
odpowiedz(s, "Harish", 1)
sprawdz("lista rozwinieta i odpowiedz wyslana", s.wyslane == [(1, TEKST)], s.wyslane)

print("=== 3. TEN SAM AUTOR DWA RAZY ===")
for nr in (4, 2):
    s = Strona(PIEC)
    odpowiedz(s, "Jan", nr)
    sprawdz("Jan, komentarz nr %d" % nr, s.wyslane == [(nr, TEKST)], s.wyslane)

print("=== 4. ZAGNIEZDZONE ODPOWIEDZI NIE MYLA ===")
for nr, kto in ((3, "Ola"), (31, "Iza")):
    s = Strona(PIEC)
    odpowiedz(s, kto, nr)
    sprawdz("%s, nr %d" % (kto, nr), s.wyslane == [(nr, TEKST)], s.wyslane)

print("=== 5. KOMENTARZA NIE MA: NIC NIE WYCHODZI ===")
s = Strona(PIEC)
w = odpowiedz(s, "Ewa", 999)
sprawdz("nie piszemy pod kims innym o tym samym nazwisku", s.wyslane == [], s.wyslane)
sprawdz("powod z numerem", "999" in str(w.get("blad")), w)
sprawdz("porazka w dzienniku", [d[0] for d in dziennik] == ["odpowiedz_pod_artykulem"], dziennik)
s = Strona(PIEC, ucieczka=True)
w = odpowiedz(s, "Harish", 1)
sprawdz("lista zabrala ze strony: nic nie wyszlo", s.wyslane == [] and w.get("blad"), (s.wyslane, w))

s = Strona(PIEC, otwiera=False)
w = odpowiedz(s, "Ewa", 5)
sprawdz("pole sie nie otworzylo: nie piszemy w pole nowego komentarza",
        s.wyslane == [] and s.fokus is None and w.get("blad"), (s.wyslane, w))

print("=== 6. STRONA BEZ NUMEROW: STARA DROGA PO NAZWISKU ===")
for formularz in (True, False):
    s = Strona(PIEC, numeruje=False, formularz=formularz)
    odpowiedz(s, "Ewa", 5)
    sprawdz("wysyla, a nie otwiera drugi raz (formularz=%s)" % formularz,
            s.wyslane == [(5, TEKST)], s.wyslane)
s = Strona(PIEC)
odpowiedz(s, "Ewa", None)
sprawdz("bez numeru w danych tez", s.wyslane == [(5, TEKST)], s.wyslane)

print("=== 7. PROBA BEZ WYSYLKI ===")
s = Strona(PIEC)
w = odpowiedz(s, "Harish", 1, wyslij=False)
sprawdz("nic nie wyslane", s.wyslane == [], s.wyslane)
sprawdz("przycisk wysylki znaleziony", w.get("przycisk_widoczny") is True, w)
sprawdz("pole wyczyszczone", w.get("posprzatane") is True and s.fokus.value == "", w)

print("=== 8. PRZEBIEG PODAJE NUMER ===")
zrodlo = pathlib.Path("agent-v2/run.py").read_text(encoding="utf-8")
wywolanie = re.search(r"browser\.wystaw_odpowiedz_pod_artykulem\((.*?)\n\s*else", zrodlo, re.S)
sprawdz("run.py przekazuje numer komentarza",
        bool(wywolanie) and 'nr_komentarza=c.get("id")' in wywolanie.group(1))

print()
print("=== WYNIK: %d zdanych, %d oblanych ===" % (zdane, oblane))
raise SystemExit(1 if oblane else 0)
