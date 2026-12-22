# -*- coding: utf-8 -*-
"""Martwa karta przegladarki nie moze zatrzymac przebiegu.

## Co bylo zepsute

17 grudnia 2026 karta padla w trakcie pomiaru statystyk. `page.close()` czekal
na odpowiedz, ktora nie mogla przyjsc, i nie ma wlasnego limitu czasu. Przebieg
stal piec dni z zalozonym zamkiem, wiec nie ruszyl zaden nastepny i nie wyszedl
ani jeden artykul.

Test uzywa prawdziwego Playwrighta: sterownika bez przegladarki, a tam, gdzie
jest zainstalowany Chromium, takze prawdziwej karty z zawieszonym zamykaniem.

BEZ PYTESTA i bez sieci. Uruchamiac z korzenia repo:
    PYTHONIOENCODING=utf-8 python agent-v2/tests/test_limit_przegladarki.py
"""
import asyncio
import importlib
import sys
import time

sys.path.insert(0, "agent-v2")
import browser   # noqa: E402

from playwright.sync_api import sync_playwright   # noqa: E402

zdane = oblane = 0


def sprawdz(nazwa, warunek, szczegol=""):
    global zdane, oblane
    if warunek:
        zdane += 1
        print("  OK    %s" % nazwa)
    else:
        oblane += 1
        print("  BLAD  %s   %s" % (nazwa, szczegol))


def jako(nazwa, funkcja):
    """Korutyna pod nazwa, jaka nosi w bibliotece."""
    funkcja.__qualname__ = nazwa
    return funkcja


def klasa_z_biblioteki(modul, nazwa):
    """Playwright do 1.6x nazywal moduly `_page`, nowsze `page`."""
    for sciezka in ("playwright._impl._" + modul, "playwright._impl." + modul):
        try:
            return getattr(importlib.import_module(sciezka), nazwa)
        except ImportError:
            continue
    return None


async def wisi():
    await asyncio.sleep(3600)


def wywolaj(obiekt, korutyna):
    """(wynik, wyjatek, sekundy) jednego wywolania przez `_sync`."""
    od = time.monotonic()
    try:
        return obiekt._sync(korutyna), None, time.monotonic() - od
    except BaseException as exc:                      # noqa: BLE001
        return None, exc, time.monotonic() - od


# 1. limit ma zapas nad najdluzszym prawidlowym wywolaniem
sprawdz("limit nie ucina najdluzszego goto",
        browser.LIMIT_WYWOLANIA_S >= 3 * browser.READ_TIMEOUT_MS * 2 / 1000)

# 2. nazwy, po ktorych poznajemy zamykanie, sa w tej wersji biblioteki te same
for modul, klasa in (("page", "Page"), ("browser_context", "BrowserContext"),
                     ("browser", "Browser")):
    close = getattr(klasa_z_biblioteki(modul, klasa), "close", None)
    nazwa = "%s.close" % klasa
    sprawdz("biblioteka nadal nazywa korutyne %s" % nazwa,
            asyncio.iscoroutinefunction(close) and close.__qualname__ == nazwa,
            getattr(close, "__qualname__", None))


# 3. `podlacz_sie` naklada limit, zanim cokolwiek otworzy
class Stop(Exception):
    pass


def _stop():
    raise Stop


prawdziwa = browser.ogranicz_czekanie_na_przegladarke
browser.ogranicz_czekanie_na_przegladarke = _stop
try:
    browser.podlacz_sie()
    sprawdz("podlacz_sie naklada limit", False, "nie zawolalo")
except Stop:
    sprawdz("podlacz_sie naklada limit", True)
finally:
    browser.ogranicz_czekanie_na_przegladarke = prawdziwa

browser.ogranicz_czekanie_na_przegladarke()
browser.ogranicz_czekanie_na_przegladarke()
browser.LIMIT_WYWOLANIA_S = 1

p = sync_playwright().start()

# 4. zawieszone zamykanie: wraca po limicie i nie rzuca
for klasa in ("Page", "BrowserContext", "Browser"):
    wynik, exc, s = wywolaj(p, jako("%s.close" % klasa, wisi)())
    sprawdz("zawieszone %s.close wraca bez wyjatku" % klasa,
            exc is None and wynik is None and 0.8 <= s < 10,
            "%r po %.1f s" % (exc, s))

# 5. zawieszone co innego niz zamykanie: rzuca, zeby blok nie szedl dalej
#    z pusta odpowiedzia
wynik, exc, s = wywolaj(p, jako("Page.evaluate", wisi)())
sprawdz("zawieszone evaluate rzuca TimeoutError",
        isinstance(exc, TimeoutError) and s < 10, "%r po %.1f s" % (exc, s))


# 6. zwykly wynik i wlasne wyjatki przechodza bez zmian
async def odpowiada():
    return 42


wynik, exc, s = wywolaj(p, jako("Page.title", odpowiada)())
sprawdz("zwykle wywolanie oddaje wynik", wynik == 42 and exc is None, repr(exc))


async def wlasny_timeout():
    raise TimeoutError("swoj")


wynik, exc, s = wywolaj(p, jako("Page.close", wlasny_timeout)())
sprawdz("cudzy TimeoutError nie jest polykany, nawet przy zamykaniu",
        isinstance(exc, TimeoutError) and str(exc) == "swoj", repr(exc))


# 7. biblioteka nadal widzi swoje slady stosu w tym samym zadaniu
async def slad():
    # 1.62 kladzie na zadaniu caly stos, nowsze wersje ramke wolajacego.
    zadanie = asyncio.current_task()
    return any(getattr(zadanie, n, None) is not None
               for n in ("__pw_stack__", "__pw_caller_frame__"))


wynik, exc, s = wywolaj(p, slad())
sprawdz("nakladka nie gubi nazwy wywolania w bledach", wynik is True, repr(exc))

p.stop()

# 8. prawdziwa karta z zawieszonym zamykaniem
p = sync_playwright().start()
try:
    przegladarka = p.chromium.launch(headless=True)
except Exception as exc:                              # noqa: BLE001
    przegladarka = None
    print("  --    bez przegladarki, pomijam probe na zywej karcie (%s)"
          % type(exc).__name__)
if przegladarka is not None:
    karta = przegladarka.new_page()

    async def zamykanie(*a, **k):
        await asyncio.sleep(3600)

    karta._impl_obj.close = jako("Page.close", zamykanie)
    od = time.monotonic()
    karta.close()
    sprawdz("prawdziwe page.close() wraca po limicie",
            0.8 <= time.monotonic() - od < 10)
    browser.LIMIT_WYWOLANIA_S = 30
    druga = przegladarka.new_page()
    druga.set_content("<b>zyje</b>")
    sprawdz("po porzuceniu karty przegladarka dziala dalej",
            druga.inner_text("b") == "zyje")
    przegladarka.close()
p.stop()

p = sync_playwright().start()
sprawdz("nastepny blok dnia moze sie podlaczyc", p.chromium is not None)
p.stop()

print("\n  %d zdanych, %d oblanych" % (zdane, oblane))
sys.exit(1 if oblane else 0)
