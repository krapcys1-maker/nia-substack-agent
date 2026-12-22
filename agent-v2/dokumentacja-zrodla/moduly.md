
### `browser_reader.py` — odczyt zrodel w osobnym procesie z ograniczeniem czasu i zachowaniem wynikow

120 wierszy, 5 funkcji na poziomie modułu, 0 klas

| funkcja | co robi |
|---|---|
| `_stop_owned_process(process)` *(wewn.)* | — |
| `_results(path)` *(wewn.)* | — |
| `_collect(command, urls, output, timeout)` *(wewn.)* | — |
| `read_pages(urls)` | — |
| `_worker(input_path, output)` *(wewn.)* | — |

### `personality.py` — opcjonalne krotkie formy osobowosci, pomiary i pamiec po publikacji; artykuly zachowuja weryfikacje

1234 wierszy, 30 funkcji na poziomie modułu, 0 klas

| funkcja | co robi |
|---|---|
| `_injection(text)` *(wewn.)* | Reject explicit role replacement; ordinary links in source posts are data. |
| `_date(value)` *(wewn.)* | — |
| `_rows(name)` *(wewn.)* | Read bounded local history; an incomplete final JSONL line is harmless. |
| `memory()` | — |
| `memory_state()` | Keep milestones after individual Notes leave the bounded prompt memory. |
| `_count(value)` *(wewn.)* | — |
| `statistics(now)` | Publishable facts only: net growth and cumulative measured Note views. |
| `voice_blocks(kind)` | Shared identity with separate opt-in conversation and restack profiles. |
| `_system(kind)` *(wewn.)* | System krotkiej formy: tozsamosc, styl, GLOS WSPOLNY, potem glos formy. |
| `_rozdziel_rubryke(temat)` *(wewn.)* | „NAZWA: polecenie" -> („NAZWA", „polecenie"). Bez nazwy oddaje ("", temat). |
| `_etykiety()` *(wewn.)* | Nazwy wszystkich rubryk presetu — do sprawdzenia, czy nie wyciekly. |
| `rozbij_dlugie_uderzenia(tekst, maks)` | Za dluga linia idzie na dwie — po granicy ZDANIA. Oddaje (tekst, ile). |
| `_valid(text, maximum, dozwolone_adresy)` *(wewn.)* | `dozwolone_adresy` — adresy, ktore SAMI podalismy w materiale. |
| `short_form(conn, run_id, kind, material, napisane_teraz, badania_projektu, uwagi, rola)` | One paid decision: respond, or remain silent. No paid repair attempts. |
| `_swiat(conn, run_id)` *(wewn.)* | Co sie w tej branzy WYDARZYLO — naglowki z datami, jako tlo notki. |
| `_fakt_z_banku()` *(wewn.)* | Jeden fakt z banku dla tej notki, albo `None`. |
| `notes(conn, run_id, ile, od)` | Rubryka daje KAT, bank daje MATERIAL — a gdy bank pusty, sama rubryka. |
| `ruch_rozmowy(kind, los)` | Jak konczy sie ten komentarz albo odpowiedz — wg wag z `config.RUCHY_ROZMOWY`. |
| `ostatnie_wlasne_rozmowy(ile)` | Nasze ostatnie opublikowane komentarze i odpowiedzi, z dziennika. |
| `notka_promujaca(conn, run_id, artykul)` | Notka promujaca NASZ artykul — ta sama droga, co kazda notka persony. |
| `_z_badaniami(conn, run_id, kind, material)` *(wewn.)* | Rozmowa o wlasnym projekcie badawczym dostaje jego dane; kazda inna idzie jak dotad. |
| `interaction(conn, run_id, kind, post)` | Adapt persona JSON to the existing browser publication contracts. |
| `_ile_razy(tekst, znak)` *(wewn.)* | Ile razy ten znak niszy pada w tekscie, jako cale slowo. |
| `o_nas(tytul, calosc)` | Czy ten post jest O NAS, czy tylko WSPOMINA o nas raz. |
| `_z_adresu(url)` *(wewn.)* | Slug adresu jako slowa — Substack wpisuje w niego temat. |
| `targets(posts)` | Free topical prefilter. The writing call makes the actual reply decision. |
| `community_candidates()` | Relevant new people need not have received a comment first. No LLM call. |
| `small_account(profile, maximum)` | Unknown size is not evidence of a small account. No paid research. |
| `remember(note, publication)` | Commit once, only after the browser confirms a new publication. |
| `remember_interaction(kind, candidate, publication, target)` | Only confirmed persona output becomes autobiographical continuity. |

### `badania.py` — wlasny projekt badawczy konta: wiedza z publicznego repo, odpowiedzi z linkiem, notka raz w tygodniu

875 wierszy, 48 funkcji na poziomie modułu, 0 klas

| funkcja | co robi |
|---|---|
| `_teraz()` *(wewn.)* | — |
| `wlaczone()` | — |
| `adres()` | — |
| `_katalog()` *(wewn.)* | — |
| `stan()` | — |
| `zapisz_stan(dane)` | — |
| `_get(url, limit)` *(wewn.)* | Jedno publiczne zapytanie. Osobna funkcja, zeby test mogl ja podstawic. |
| `_api(sciezka)` *(wewn.)* | — |
| `_pomijane(tekst)` *(wewn.)* | — |
| `_ranga_pliku(sciezka)` *(wewn.)* | Ktory wzorzec z `badania.pliki` pasuje; wczesniejszy = wazniejszy dokument. |
| `czysc_md(tekst)` | Markdown bez obrazkow, komentarzy i celow linkow — sama tresc. |
| `_obcy_jezyk(tekst)` *(wewn.)* | Dokument w innym jezyku niz angielski — po udziale liter spoza ASCII. |
| `_wstrzykniecie(tekst)` *(wewn.)* | — |
| `potnij(sciezka, tekst)` | Dokument na fragmenty po naglowkach i akapitach, kazdy z tytulem i sekcja. |
| `_z_csv(sciezka, tekst)` *(wewn.)* | Wiersz katalogu literatury = jeden fragment „kolumna: wartosc". |
| `zbuduj(archiwum, sha, teraz)` | Indeks z archiwum .tar.gz. Czytamy z pamieci, niczego nie rozpakowujemy na dysk. |
| `_odcisk_zasad()` *(wewn.)* | Zmiana wyboru plikow albo filtra w presecie wymaga nowego indeksu. |
| `_wczytaj()` *(wewn.)* | — |
| `_zapisz_indeks(dane)` *(wewn.)* | — |
| `baza(teraz, wymus)` | Indeks repo, odswiezony najwyzej raz na `SWIEZOSC_H`. |
| `slowa(tekst)` | — |
| `szukaj(dane, pytanie, tlo, ile)` | BM25 po fragmentach. Slowa pytania waza wiecej niz slowa wpisu, pod ktorym stoi. |
| `_ile(slowo, tekst)` *(wewn.)* | — |
| `_ma_znak(tekst, prog)` *(wewn.)* | Czy tekst dotyczy badan. „a + b" znaczy: oba slowa, pierwsze co najmniej `prog` razy. |
| `_nasz_wpis(tekst)` *(wewn.)* | Czy to nasz wpis o badaniach. Substack oddaje 400 znakow, wiec link z konca ginie. |
| `temat_rozmowy(tekst, nad)` | Komentarz, ktory ktos zostawil u nas: czy rozmowa jest o naszych badaniach. |
| `pytanie_o_badania(k)` | Wpis z listy oczekujacych: pytanie albo zarzut dotyczacy badan. Zawsze odpisujemy. |
| `linkow_dzis(teraz)` | Ile dzis naszych komentarzy u obcych ma juz link do repo — z dziennika. |
| `dla_rozmowy(kind, material)` | Material o badaniach dla tej odpowiedzi albo `None`, gdy rozmowa jest o czym innym. |
| `polecenie_rozmowy(kind)` | — |
| `liczby(tekst)` | — |
| `liczby_spoza(tekst, zrodlo)` | Liczby z tekstu, ktorych nie ma w materiale. Ulamek 0.25 pokrywa tez „25 points". |
| `uwagi_do_rozmowy(tekst, kind, material, badania)` | Co w gotowej odpowiedzi jest zle — sprawdza kod, nie drugi model. |
| `zarzuty(conn, run_id, tekst, material)` | Zdania o projekcie, ktorych material nie potwierdza. Awaria sprawdzenia = brak zarzutow. |
| `mowi_o_projekcie(tekst, deklaracja, material)` | Czy pod ta odpowiedzia ma stanac link. Kazde zdanie o projekcie go dostaje. |
| `z_linkiem(tekst)` | ADRES DOKLEJA KOD — zawsze ten sam, pelny i w osobnej ostatniej linii. |
| `termin(teraz)` | Ostatni dzien notki, ktory juz nastapil — wypadniety przebieg nie gubi tygodnia. |
| `nalezna(teraz, dane_stanu)` | — |
| `watki(readme)` | Wiersze tabel i punkty list z sekcji README wskazanych w presecie — kandydaci na notke. |
| `wybierz_watek(lista, dane_stanu)` | Nowy wiersz README, potem nieopisany z sekcji najdawniej uzytej, na koncu najstarszy. |
| `nowosci(od, do)` | Pierwsze linie commitow od poprzedniej notki, bez scalen i bez pomijanych tematow. |
| `material_notki(dane, dane_stanu)` | — |
| `uwagi_do_notki(tekst, material)` | — |
| `napisz_notke(conn, run_id, material)` | Notka w glosie persony; kod sprawdza i najwyzej trzy razy oddaje do poprawki. |
| `przygotuj_notke(conn, run_id)` | (notka w ksztalcie `personality.notes`, material) albo dwa puste slowniki. |
| `zapisz_probe(teraz)` | — |
| `zapisz_publikacje(material, tekst, wynik, teraz)` | — |
| `main(argv)` | Proba: pisze naprawde (platne), nie publikuje i nie zmienia stanu notek. |

### `call_runtime.py` — terminy operacji i zuzycie; worker nie zapisuje do bazy

130 wierszy, 6 funkcji na poziomie modułu, 2 klas

| funkcja | co robi |
|---|---|
| `observe()` | — |
| `capture(usage, provider)` | — |
| `token_limit(default)` | — |
| `check()` | — |
| `watch(resource)` | — |
| `invoke(state, fn)` | Bound even a transport that blocks; close it without blocking the caller. |

### `result_cache.py` — cache zalezne od tresci i czasu waznosci

43 wierszy, 5 funkcji na poziomie modułu, 0 klas

| funkcja | co robi |
|---|---|
| `digest(value)` | — |
| `read(path, max_age)` | — |
| `write(path, value)` | — |
| `write_json(path, value)` | Replace a JSON document atomically, keeping the prior file on failure. |
| `code_fingerprint(root)` | — |

### `feed_cache.py` — trwaly zapas RSS/Atom i przerwy po awarii osobno dla kazdego URL i instancji

75 wierszy, 2 funkcji na poziomie modułu, 0 klas

| funkcja | co robi |
|---|---|
| `_valid(body)` *(wewn.)* | — |
| `fetch(directory, url, request, now)` | Return validated XML and provenance; never refresh cache age on failure. |

### `interaction_history.py` — odrzuca potwierdzone cele komentarzy przed pisaniem

53 wierszy, 3 funkcji na poziomie modułu, 0 klas

| funkcja | co robi |
|---|---|
| `target_key(value)` | — |
| `confirmed_targets(directory)` | — |
| `unhandled(posts, directory)` | Only confirmed target IDs are excluded; failed attempts remain eligible. |

### `insights.py` — raport kosztow, porownywalnych pomiarow i decyzji researchu; tylko odczyt

284 wierszy, 9 funkcji na poziomie modułu, 0 klas

| funkcja | co robi |
|---|---|
| `moment(value)` | — |
| `number(value)` | — |
| `read_json(path, default)` | — |
| `rows(path, warnings)` | — |
| `at_window(records, published, hours, now, field)` | Latest measured value at/before the horizon, no more than 2h earlier. |
| `graph_windows(card, published, measured)` | Extract mature primary curves only; no invented values for missing windows. |
| `channel(value)` | — |
| `collect(directory, days, now)` | — |
| `main()` | — |

### `research_tasks.py` — slad wyboru tematu i brakow w dowodach; ukierunkowuje istniejaca druga probe researchu

60 wierszy, 3 funkcji na poziomie modułu, 0 klas

| funkcja | co robi |
|---|---|
| `decision(directory, run_id, stage, **details)` | Operational trace only. It never becomes a writer instruction. |
| `snapshot(directory, run_id, brief, corpus, missing)` | Keep exact source URLs and short excerpts, separate from confirmed evidence. |
| `followup(directory, run_id, brief, corpus, min_sources, min_primary)` | Refine the already-budgeted retry, without adding an LLM call or a loop. |

### `retry_policy.py` — Retry-After i trwale przerwy przed kolejnym zapytaniem do serwera

46 wierszy, 4 funkcji na poziomie modułu, 0 klas

| funkcja | co robi |
|---|---|
| `retry_after(headers, now)` | Retry-After can be seconds or an HTTP date; malformed values are ignored. |
| `path_for(directory, scope)` | — |
| `remaining(path)` | — |
| `defer(path, seconds)` | — |

### `run.py` — rozdzielnik — ścieżka artykułu i ścieżka dnia

3499 wierszy, 31 funkcji na poziomie modułu, 1 klas

| funkcja | co robi |
|---|---|
| `_utf8_stdout()` *(wewn.)* | Konsola Windows domyślnie cp1252 i wywala się na polskich znakach. |
| `cached(stage, produce, use_cache)` | — |
| `odmow_publikacji_z_kopii(wyslij)` | Kopia testowa nie ma prawa nic opublikowac. Nigdy. |
| `zajmij_zamek()` | Nie pozwala dwóm przebiegom działać naraz. |
| `opis_celu(cel)` | Co wiedzielismy o celu w chwili pisania — do dziennika. |
| `zostal_czas(na_co, potrzeba_s)` | Czy zdazymy jeszcze cokolwiek zrobic przed koncem czasu przebiegu. |
| `_pod_rzad_w_bloku(co, na_co)` *(wewn.)* | Ile porazek pod rzad naliczyl TEN blok, odkad sie zaczal. |
| `rytm(co, na_co, stan)` | Przerwa MIEDZY dwoma dzialaniami tego samego rodzaju. |
| `_do_konca_limitu_rozmow(teraz)` *(wewn.)* | Ile sekund do chwili, w ktorej kolejna rozmowa zmiesci sie w limicie godziny. |
| `promuj_artykul(conn, run_id, wyslij, rytm_stanu)` | Jedna notka promujaca swiezy artykul — PONAD dzienny przydzial notek. |
| `notka_o_badaniach(conn, run_id, wyslij, rytm_stanu)` | Raz w tygodniu notka o wlasnym projekcie badawczym — PONAD dzienny przydzial. |
| `zmiesci_sie(rodzaj, ile, udzial)` | Ile z zaplanowanych dzialan NAPRAWDE zmiesci sie w czasie przebiegu. |
| `ile_przebiegow_zostalo(conn)` | Ile przebiegow dnia jeszcze bedzie, wliczajac biezacy. |
| `_po_zmianie_tematu(kiedy)` *(wewn.)* | Czy ten wpis jest z obecnej epoki konta. |
| `_slug(tekst)` *(wewn.)* | Nazwa do porownywania: same litery i cyfry ASCII, malymi. |
| `_slug_hosta(host)` *(wewn.)* | Pierwszy czlon adresu jako slug: `www.imienazwisko.com` -> `imienazwisko`. |
| `_reakcje_z_dziennika()` *(wewn.)* | Jeden przebieg po dzienniku, dwie odpowiedzi o tych samych ludziach. |
| `kogo_juz_dotknelismy()` | Slugi nazw ludzi, ktorzy zareagowali na NASZA tresc — z dziennika. |
| `nasi_czytelnicy()` | Uchwyty ludzi, ktorzy JUZ nas czytaja — z `czytelnicy.jsonl`. Tylko odczyt. |
| `reagujacy_jako_cele()` | Ludzie, ktorzy zareagowali na nasza tresc, jako CELE WPROST. Zero sieci. |
| `_przeplot(pierwsza, druga)` *(wewn.)* | Na przemian z dwoch list; gdy jedna sie konczy, druga idzie dalej. |
| `cele_wedlug_pierwszenstwa(historia)` | Hosty do zaczepienia, w kolejnosci pierwszenstwa. Zero sieci. |
| `znane_za_duze()` | Uchwyty, ktore JUZ ZMIERZYLISMY jako za duze. Z dziennika, bez sieci. |
| `powod_pustej_puli(rachunek)` | Zdanie do dziennika, gdy po odsianiu nie zostal nikt. |
| `kogo_juz_subskrybujemy()` | Uchwyty, na ktore subskrypcja NIE MA JUZ CO wysylac. Z dziennika, bez sieci. |
| `czy_juz_subskrybujemy(host, zamkniete, pamiec)` | Czy ten HOST wskazuje konto, na ktore nie ma juz po co wchodzic. |
| `dzien(conn, run_id, wyslij)` | Jeden dzień pracy konta: notki, komentarze, odpowiedzi, polubienia. |
| `_sygnal_ma_zostawic_slad()` *(wewn.)* | Zamienia SIGTERM na wyjatek, zeby przebieg zdazyl sie zapisac. |
| `main()` | — |
| `_done(conn, run_id, stage)` *(wewn.)* | — |
| `_summary(conn, run_id)` *(wewn.)* | — |

### `stages.py` — wszystkie etapy myślowe; nie dotyka przeglądarki

9647 wierszy, 169 funkcji na poziomie modułu, 0 klas

| funkcja | co robi |
|---|---|
| `_na_kanal(nazwa)` *(wewn.)* | Wszystko, co ta funkcja zaplaci, ksieguje sie na kanal `nazwa`. |
| `_blok_stylu()` *(wewn.)* | Opis glosu z presetu — albo jawne „bez uwag", zeby sekcja nie byla pusta. |
| `_blok_presetu(nazwa)` *(wewn.)* | Blok `prompty/<nazwa>.md` z presetu — albo jego zdanie zastepcze. |
| `_blok_domen()` *(wewn.)* | Hosty dokumentow pierwotnych z presetu, jako jedna linia dla dyskoverii. |
| `_blok_przykladow(klucz, gdy_pusto)` *(wewn.)* | Przyklady z niszy jako lista punktow — albo polecenie, gdy ich nie ma. |
| `_blok_po_ludzku()` *(wewn.)* | Wspolny blok „nie brzmij jak maszyna" — JEDNO zrodlo, nie cztery kopie. |
| `_pola_wspolne()` *(wewn.)* | Nisza, marka i jezyk — czytane z configu przy KAZDYM wywolaniu. |
| `_prompt(name, **fields)` *(wewn.)* | — |
| `recent_angles(conn, limit)` | Ostatnie kąty redakcyjne — wejście do reguły różnorodności. |
| `tematy_do_porownania(conn, limit)` | Poprzednie artykuly w postaci NADAJACEJ SIE DO POROWNANIA. |
| `review(conn, run_id, card, draft)` | Etap 8 — recenzja: rozliczenie kazdego zdania (DeepSeek V4 Pro). |
| `ocen_forme(conn, run_id, draft)` | Obserwacja formy: beaty, eskalacja, moment przyłapania, znajomość otwarcia. |
| `ostatnie_uwagi(ile)` | Co zarzucono OSTATNIM artykulom — do promptu pisarza. |
| `poprzednie_teksty(ile, pomin_tresc)` | Treści kilku ostatnich artykułów — materiał dla bramki ODCISK_FORMY. |
| `_nazwa_zrodla(conn, url)` *(wewn.)* | Nazwa źródła zamiast gołego adresu. |
| `save(conn, run_id, topic, card, draft, status, blocked_by, notes)` | Etap 9 — zapis. Artykuł do szuflady: baza + plik .md. |
| `pisarz_z_persona()` | Writing and prompt preview must choose the same persona route. |
| `system_pisarza()` | System artykulu. Z wlaczona persona NIESIE TOZSAMOSC, a nie „anonimowa marke". |
| `karta_dla_pisarza(card, teraz)` | Karta bez zastrzezenia, ktorego nie wolno opublikowac. |
| `usun_stopke_o_zrodlach(tekst, card)` | Zdania „Figures checked against sources to <data>." NIE MA W ARTYKULE. |
| `write(conn, run_id, card, glebokosc)` | Etap 7 — artykuł, modelem wybranym w presecie dla roli `write`. |
| `_ile_reakcji(k)` *(wewn.)* | „(reakcji: N)" TYLKO wtedy, gdy zrodlo to pole w ogole wypelnia. |
| `_po_rowno_ze_zrodel(komentarze, ile)` *(wewn.)* | Wycinek listy, ktory NIE MOZE zaglodzic zadnego miejsca rozmowy. |
| `wybierz_do_odpowiedzi(conn, run_id, komentarze)` | Komu odpisac, gdy komentarzy jest wiecej niz kilka. |
| `reply_to(conn, run_id, comment, evidence)` | Odpowiedź na komentarz pod własną treścią — do szuflady. |
| `plan_tygodnia(dzien_artykulu)` | Harmonogram tygodnia: co i kiedy wychodzi. |
| `grafika(conn, run_id, draft, sciezka_artykulu)` | Nagłówek graficzny artykułu. |
| `_akapity_tresci(body)` *(wewn.)* | Akapity artykulu BEZ naglowkow, listy zrodel i stopek. |
| `_miejsce_na_drugi_obraz(akapity)` *(wewn.)* | Po ktorym akapicie stanie drugi obraz. `-1`, gdy tekst jest za krotki. |
| `grafika_srodek(conn, run_id, draft, sciezka_artykulu, unikaj)` | DRUGI obraz, w srodku tekstu. Decyzja wlasciciela z 9 wrzesnia 2026. |
| `_wiek_konta_w_dniach(conn)` *(wewn.)* | Ile dni działa to konto — liczone od pierwszego przebiegu w bazie. |
| `budzet_dnia(conn)` | Ile czego agent może dziś zrobić — losowane z widełek, nie stałe. |
| `_zapisz_budzet_dnia(dzien, budzet, rozbieg)` *(wewn.)* | Zapisuje, ile agent SOBIE ZALOZYL na ten dzien. |
| `sesje_dnia()` | Rozkłada dzień na kilka posiedzeń zamiast jednego ciągu. |
| `losuj_odstep(co)` | Losuje przerwę, ale jej NIE odsypia. |
| `sredni_odstep(co)` | Srednia przerwa tego rodzaju — z koszykow, gdy sa, inaczej srodek widelek. |
| `rodzaj_komentarza(k)` | spam / pusty / pytanie / niezgoda / rozmowa / zwykly — bez modelu, za darmo. |
| `_klucz_komentarza(k)` *(wewn.)* | — |
| `_plik_decyzji()` *(wewn.)* | — |
| `_wczytaj_decyzje(plik)` *(wewn.)* | — |
| `_zapisz_decyzje(plik, dane, teraz)` *(wewn.)* | — |
| `zdecyduj_o_odpowiedziach(czekaja)` | Ktore komentarze u nas dostana odpowiedz. Reszta zostaje bez — swiadomie. |
| `zapamietaj_decyzje(k, decyzja, powod)` | Zmiana decyzji po fakcie — np. model zamilkl, wiec nie pytamy go znowu jutro. |
| `odczekaj(co, ile)` | Przerwa po działaniu, dobrana do tego, ile ono zajmuje CZLOWIEKOWI. |
| `_klucz_faktu(tekst)` *(wewn.)* | Odcisk faktu odporny na przestawienie słów i inną liczbę w tym samym zdaniu. |
| `tekst_faktu(x)` | Fakt bywa slownikiem (`{"fact": ..., "url": ...}`), a bywa samym zdaniem. |
| `wczytaj_zuzyte()` | — |
| `zapisz_zuzyte(nowe)` | Pamięć zużytych ciekawostek — poza bazą, bo budżet to cztery tabele. |
| `wybierz_cele(conn, run_id, posty)` | Które posty z kanału zasługują na komentarz. |
| `_o_tym_juz_pisalismy(wpis, rdzenie)` *(wewn.)* | Czy o tej pozycji z kanalu juz byla notka — po RDZENIACH, nie po adresie. |
| `zaczyn_z_kanalow(ile, ze_skrotem, max_dni)` | Tematy, o ktorych mowi sie w tym tygodniu — do promptu, nie do cytowania. |
| `_rdzen_wydarzenia(w)` *(wewn.)* | Klucz zdarzenia: posortowane slowa rdzenia, zeby ta sama premiera |
| `_nowe_wydarzenia(wydarzenia)` *(wewn.)* | Ktore z tych zdarzen sa NOWE — czyli nie dobieralismy juz o nich materialu. |
| `_wydarzenie_w_fakcie(w, fakt)` *(wewn.)* | Czy ten fakt jest O TYM wydarzeniu. |
| `_zapamietaj_wydarzenia(nowe, znane, ile, fakty)` *(wewn.)* | Zapisuje, ze o tych zdarzeniach material JUZ WROCIL. |
| `_przebiegi_z_bankiem_dzis(conn)` *(wewn.)* | Ile PRZEBIEGOW dobieralo dzis material do banku. |
| `_polecenie_premiery(wydarzenia, ile)` *(wewn.)* | Polecenie o premierze do promptu ciekawostek — albo PUSTY NAPIS. |
| `znajdz_ciekawostki(conn, run_id, ile, na_artykul)` | Materiał na notki w dni bez artykułu. |
| `kuplet_korygujacy(tekst)` | Czy tekst uzywa ruchu „nie X. Y." — zaprzeczenie, potem poprawka. |
| `zdania_z_tikiem(tekst)` | TE SAME trzy postacie tiku, ale oddane jako ZDANIA, nie jako „tak/nie". |
| `ostatnie_otwarcia(rodzaj, ile)` | Pierwsze slowa ostatnich notek — zeby kolejna nie zaczela sie tak samo. |
| `wiek_zrodla_w_dniach(data_zrodla, teraz)` | Ile dni ma zrodlo. None, gdy daty nie da sie odczytac. |
| `nazywa_wersje(tekst)` | Czy zdanie nazywa konkretna wersje produktu. Zwraca ja albo pusty napis. |
| `swiezosc_karty(card, teraz)` | Ile lat ma material, na ktorym stanie artykul. Zwraca uwagi, nie werdykt. |
| `swiezosc_faktu(fakt, teraz)` | Czy ten fakt nadaje sie do wystawienia DZISIAJ. |
| `ostatnie_notki(ile)` | TRESCI ostatnich wystawionych notek — zeby nie napisac drugi raz tego samego. |
| `_notki_z_dziennika(kawalek)` *(wewn.)* | Teksty UDANYCH notek z podanego kawalka dziennika, w kolejnosci zapisu. |
| `_sygnatura_rdzeni()` *(wewn.)* | Odcisk SPOSOBU liczenia rdzeni, nie tresci. |
| `_wczytaj_skrot_notek()` *(wewn.)* | Skrot z dysku albo pusty. Uszkodzony plik to pusty skrot, nie awaria. |
| `pamiec_wystawionych()` | Odciski WSZYSTKICH wystawionych notek. Pamiec nie ma konca. |
| `_przytnij_pamiec(odciski)` *(wewn.)* | Zamienia odciski na zbiory i honoruje `config.PAMIEC_NOTEK`. |
| `_zapisz_skrot_notek(odciski, bajtow, glowa, glowa_bajtow, sygnatura)` *(wewn.)* | Zapisuje skrot. NIGDY nie przerywa dnia. |
| `_opis_typu(note_type)` *(wewn.)* | Opis typu, a przy MYSLI takze PRZYDZIELONY ksztalt. |
| `note(conn, run_id, note_type, evidence, link, note_form, etap)` | Jedna notka danego typu i danej FORMY — do szuflady. |
| `_pola_ksztaltu(ksztalt, pomin)` *(wewn.)* | Nazwy pol z kontraktu na odpowiedz, bez klucza opakowujacego. |
| `zakwestionuj_promocje(url, powod, skad)` | Artykul, ktorego notka promujaca odpadla na sprawdzeniu faktow. |
| `zapamietaj_niewystawiony(sciezka, powod)` | Zapisuje, ze gotowy artykul lezy na dysku i nie poszedl w swiat. |
| `niewystawiony_artykul()` | Artykul czekajacy na ponowna probe, albo None. NIGDY nie rzuca. |
| `odnotuj_probe_artykulu(powod)` | Podbija licznik prob i oddaje nowa wartosc. Zero, gdy znacznika nie ma. |
| `zapomnij_niewystawiony()` | Tekst jest publiczny — znacznik znika. |
| `ostatni_wystawiony_artykul()` | Kiedy (UTC) wyszedl ostatni artykul potwierdzony przez Substack. NIGDY nie rzuca. |
| `zapisz_do_promocji(url, tytul, tekst)` | Zapisuje opublikowany artykul do promowania przez kolejne dni. |
| `wczytaj_promocje()` | — |
| `artykul_do_promocji()` | Artykul, ktory dzis czeka na notke promujaca — najwyzej JEDNA na dobe. |
| `odhacz_promocje(url, tekst)` | Odnotowuje, ze artykul dostal dzis swoja notke promujaca — I CO W NIEJ BYLO. |
| `_slowa(tekst)` *(wewn.)* | Znaczace slowa tekstu, obciete do rdzenia. |
| `_zderzenie(x, y, min_wspolnych, prog)` *(wewn.)* | To samo pytanie co `_o_tym_samym`, ale na GOTOWYCH rdzeniach. |
| `nazwy_wlasne(tekst)` | Nazwy wlasne i identyfikatory z tekstu, sprowadzone do jednej postaci. |
| `wspolna_nazwa(a, b, korpus, maks_czestosc)` | Nazwa wlasna, ktora wystepuje w OBU tekstach i jest rzadka w korpusie. |
| `_o_tym_samym(a, b, min_wspolnych, prog)` *(wewn.)* | Czy dwa teksty mowia o tej samej rzeczy. |
| `teksty_ostatnich_notek(ile)` | Tresci ostatnich notek — do porownania po NAZWACH WLASNYCH. |
| `wybierz_material(zapas, unikaj, wczesniej, teksty)` | Bierze fakt, ktory NIE jest o tym samym, co juz dzis wystawiamy. |
| `ramie(nazwa, miejsce, dzien)` | Ramie jednostki w eksperymencie przeplatanym: "on", "off" albo "" (nie trwa). |
| `_chron_bank_notek()` *(wewn.)* | No publication happens during drafting: restore borrowed ideas on failure. |
| `notki_dnia(conn, run_id, dzien_artykulu, karta, ciekawostki, link_artykulu, ile, od)` | Do pieciu notek z dziennego planu, kazda z innego materialu. |
| `ocen_restack(conn, run_id, notka)` | Czy podac te notke dalej i z jakim zdaniem. |
| `_podloga_z_pamieci(tekst)` *(wewn.)* | Dwie podlogi, ktore dzialaja BEZ karty dowodowej. |
| `_otwarcie_formulka(zdanie)` *(wewn.)* | Czy zdanie zaczyna sie od zapowiedzi ruchu zamiast od samego ruchu. |
| `sprawdz_fakty(conn, run_id, post)` | Szuka faktów do komentarza, zamiast pozwolić modelowi pisać z pamięci. |
| `bez_wstrzykniecia(tekst, wlasny_adres_ok)` | Czy w naszym tekscie nie ma sladu cudzych POLECEN. |
| `_status_twierdzenia(c)` *(wewn.)* | Status twierdzenia, znormalizowany. NIEZNANA ETYKIETA ZNACZY `unverified`. |
| `przygotuj_artykul_do_publikacji(conn, run_id, draft, card, review_report)` | Repair a factual problem within the existing quota; defer only this article. |
| `zweryfikuj(conn, run_id, tekst, kontekst)` | Sprawdza to, co model NAPISAŁ — nie to, czego szukał przed pisaniem. |
| `_zapora_notki(tekst)` *(wewn.)* | Pusty napis, gdy tekst notki przechodzi zapory. Inaczej powod. |
| `_zapora_komentarza(tekst)` *(wewn.)* | To samo dla komentarza — ale komentarz ma zapore o jedna wiecej. |
| `_liczby_zarzutu(c)` *(wewn.)* | Liczby z zarzutu, znormalizowane — po nich rozpoznajemy TEN SAM fakt. |
| `_slowa_zarzutu(c)` *(wewn.)* | Slowa tresciowe z samego twierdzenia — drugi sygnal tozsamosci. |
| `_adres_zarzutu(c)` *(wewn.)* | — |
| `_ten_sam_zarzut(a, b)` *(wewn.)* | Czy dwa zarzuty mowia o tym samym fakcie. ZACHOWAWCZO, i to celowo. |
| `napraw_obalone(conn, run_id, tekst, audyt)` | Try one bounded repair, then validate the replacement independently. |
| `comment_on(conn, run_id, post, fakty)` | Komentarz do cudzego posta — do szuflady. |
| `fallback_card(question, evidence)` | Karta złożona z dowodów bez modelu — gdy synteza padnie. |
| `synthesis(conn, run_id, question, evidence)` | Etap 6 — karta dowodowa (DeepSeek V4 Pro). |
| `_plaski(t)` *(wewn.)* | Tekst do porownania cytatu ze zrodlem — BIALE ZNAKI I TYPOGRAFIA, koniec. |
| `_jest_w_dokumencie(cytat, dokument)` *(wewn.)* | Czy fragment naprawde stoi w tekscie, ktory model dostal. |
| `_sklasyfikuj_jedno(conn, run_id, question, source)` *(wewn.)* | Jedno źródło przez klasyfikator. `None`, gdy odpada. |
| `classify(conn, run_id, question, corpus, wiodacy_url)` | Etap 5 — klasyfikacja i wyciąg fragmentów (DeepSeek). |
| `_dobierz_przegladarka(conn, run_id, brakujace, juz_mamy)` *(wewn.)* | Drugie podejscie do stron, ktore zwyklemu pobieraniu daly pusty szkielet. |
| `fetch(conn, run_id, sources)` | Etap 4 — pobranie stron. Zwykły HTTP, żadnego modelu, 0 USD. |
| `_host(url)` *(wewn.)* | — |
| `hosty_ktore_nigdy_nie_dzialaly(conn, min_prob)` | Hosty, ktore probowalismy >=2 razy i ANI RAZU sie nie udalo. |
| `discovery(conn, run_id, question, recent_domains, tylko_pierwotne)` | Etap 3 — dyskoveria zrodel (DeepSeek V4 Pro + web_search dostawcy). |
| `feasibility(conn, run_id, topics)` | Etap 2 — tani odsiew przed drogą dyskoverią (DeepSeek). |
| `podsumowanie_dzialan(dni)` | Ile czego WYSZLO w ostatnich `dni` dniach, wobec normy z configu. |
| `powody_porazek(dni)` | Dlaczego dzialania sie NIE UDALY — pogrupowane, najczestsze pierwsze. |
| `_powod_przegranej(klucz_zwyciezcy, klucz_tematu)` *(wewn.)* | Ktory skladnik klucza sortowania ROZSTRZYGNAL, i jakimi wartosciami. |
| `_pisze_do_produkcji(sciezka)` *(wewn.)* | Czy ta sciezka to PRAWDZIWY katalog danych, a nie katalog testu. |
| `zapisz_przegranych(przegrani, run_id)` | Dopisuje do dziennika tematy, ktore NIE wygraly, z powodem przegranej. |
| `pick_topic(topics, assessments, run_id, wczesniejsze)` | Wybiera temat leksykograficznie wedlug dziewieciu kryteriow. |
| `scout(conn, run_id, count)` | Etap 1 — skaut tematow. |
| `bank_fragmentow(conn, dni)` | Nieuzyte fragmenty ze wszystkich artykulow — zaplacone i nieprzeczytane. |
| `bibliotekarz(conn, run_id, bank)` | Grupuje bank po MECHANIZMIE. Model proponuje, KOD weryfikuje. |
| `wczytaj_bank_notek()` | Gotowe notki czekajace na swoj moment. Plik, nie tabela — limit czterech |
| `dopisz_do_banku_notek(notki)` | Dokłada notki do banku, pomijajac te, ktore juz tam sa. |
| `wez_z_banku_notek(ile)` | Wyjmuje najstarsze niewykorzystane notki i ZNACZY je jako wyjete. |
| `stan_banku_notek()` | Ile mamy zapasu — do wypisania przy starcie przebiegu. |
| `_ocena_historii_persony(result, card)` *(wewn.)* | Measure supported story threads without imposing an institutional essay. |
| `warto_pisac(conn, run_id, card)` | Etap przed pisarzem: czy jest tu luka, ktora obcy poczuje. |
| `zbierz_pytania(wpisy)` | Wyławia z odpowiedzi czytelnikow te, ktore sa PYTANIAMI, i zapisuje je. |
| `wczytaj_pytania()` | Pula pytan czytelnikow. Uszkodzony plik to pusta pula, nie awaria. |
| `pytania_dla_skauta(ile)` | Najswiezsze pytania czytelnikow, gotowe do wklejenia w prompt skauta. |
| `_to_pdf(odpowiedz, url)` *(wewn.)* | Czy to PDF. Naglowek jest wiarygodniejszy od koncowki adresu. |
| `_tekst_z_pdf(dane, max_stron)` *(wewn.)* | Warstwa tekstowa PDF-a. |
| `bramka_kandydata(k)` | Czy z tego da sie zrobic notke. Sprawdza KOD, nie model. |
| `wczytaj_indeks()` | Indeks kandydatow. Uszkodzony plik NIE udaje juz pustego banku. |
| `_zapisz_indeks(indeks)` *(wewn.)* | Zapis ATOMOWY: najpierw plik obok, potem podmiana jednym ruchem. |
| `_stale_sygnaly(topics, pola)` *(wewn.)* | Ktore z pol mialy TE SAMA wartosc u WSZYSTKICH kandydatow. |
| `_precedens_ok(p)` *(wewn.)* | Czy ten wpis to naprawde precedens, a nie wypelniacz. |
| `_wspolna_kotwica(a, b)` *(wewn.)* | Czy oba zdania mowia o tej samej NAZWIE albo tej samej LICZBIE. |
| `_bez_liczb(t)` *(wewn.)* | Zdanie z liczbami zastapionymi znacznikiem — do porownania szkieletu. |
| `_to_aktualizacja(nowy, stary)` *(wewn.)* | TO SAMO ZDANIE, INNE LICZBY — czyli nowe ustalenie, nie powtorka. |
| `dopisz_kandydatow(kandydaci)` | Przepuszcza kandydatow przez bramke i dokłada do indeksu. |
| `wez_kandydatow(ile, na_artykul, unikaj_artykulowych, zostaw)` | Wyjmuje kandydatow gotowych do pisania i ZNACZY ich jako uzytych. |
| `zapomnij_fakty_przebiegu()` | Czysci pamiec wydanych faktow — dla testow i dlugo zyjacego procesu. |
| `fakt_na_notke()` | Jeden fakt z banku dla notki — albo `None`, gdy bank ma go zostawic. |
| `co_zadzialalo(ile)` | NASZE wlasne notki z ZMIERZONYM odbiorem — material dla sedziego banku. |
| `_tabela_odbioru(naj, ile)` *(wewn.)* | Najlepiej i najgorzej przyjete notki, gotowe do wklejenia w prompt. |
| `posortuj_bank(conn, run_id, ile)` | Ustawia bank pomyslow od najmocniejszego i wyrzuca slabe. |
| `_termin_waznosci(dni)` *(wewn.)* | Kiedy ta kandydatura przestaje byc tematem. Data z godzina, w UTC. |
| `_z_obecnej_epoki(k)` *(wewn.)* | Czy ta kandydatura powstala PO ostatniej zmianie tematu konta. |
| `_po_terminie(k)` *(wewn.)* | Czy kandydatura jest juz po swoim terminie przydatnosci. |
| `bank_pelny()` | Czy zapas wystarczy, zeby NIE placic za nowe szukanie. |
| `zwroc_kandydatow(kandydaci)` | Oddaje do puli kandydatow, ktorych ostatecznie NIE uzyto. |
| `oznacz_uzyty(fakt)` | Odhacza w indeksie fakt, ktory NAPRAWDE poszedl w swiat. |
| `zapas_banku()` | Ile tematow naprawde da sie wziac: wolne, z obecnej epoki, w terminie. |
| `uzupelnij_bank(conn, run_id)` | Dobiera swieze tematy do banku, ZANIM notki i artykul go wyczerpia. |
| `stan_indeksu()` | Ile mamy zapasu i ile odsialismy — do wypisania przy starcie. |
| `korpus_fedreg(ile_dokumentow, ile_gestych)` | Preambuly przepisow, w ktorych regulator ODPOWIADA na zastrzezenia. |
| `kandydaci_z_fedreg(conn, run_id, dokument)` | Wyciaga kandydatow z jednej preambuly i oddaje w ksztalcie indeksu. |

### `browser.py` — cała styczność z Substackiem; nie woła modelu

7352 wierszy, 128 funkcji na poziomie modułu, 3 klas

| funkcja | co robi |
|---|---|
| `opis_bledu(exc, limit)` | Nazwa wyjatku i POWOD — nie sam naglowek. |
| `wymagaj_wlasciwego_konta(page)` | Verify the logged-in principal, independently of the public profile. |
| `wlasciwe_konto(page)` | — |
| `pod_rzad_nieudanych(rodzaj)` | Ile porazek tego rodzaju poszlo BEZPOSREDNIO po sobie w tym przebiegu. |
| `slad_przebiegu()` | Podsumowanie tego, co ten proces zrobil — do wypisania na koncu. |
| `dopisz_wynik(rodzaj, wynik, **szczegoly)` | Jeden wpis na dzialanie — takze wtedy, gdy sie NIE UDALO, i z powodem. |
| `zapisz_w_dzienniku(rodzaj, **szczegoly)` | Dziennik DZIALAN, nie wywolan modelu. |
| `z_dziennika_dzis()` | Ile komentarzy i polubien poszlo dzis — wedlug naszego zapisu. |
| `naprawde_wyslac(wyslij, co)` | Ostatnie sito przed KAZDYM dzialaniem widocznym publicznie. |
| `zalogowany(context)` | Twarde sprawdzenie: albo jest ciasteczko sesji, albo go nie ma. |
| `dni_do_wygasniecia()` | Ile dni zostało sesji. None, gdy sesji nie ma wcale. |
| `wymagaj_sesji()` | Sprawdza sesję przed pracą i mówi wprost, gdy trzeba się zalogować. |
| `_chrome_odpowiada()` *(wewn.)* | — |
| `uruchom_chrome()` | Otwiera Chrome na trwałym profilu agenta, jeśli jeszcze nie działa. |
| `rozgrzej(context)` | Pozwala Cloudflare wydać zgodę dla adresu, z którego akurat działamy. |
| `plaski(tekst)` | Tekst sprowadzony do znakow, ktore SAMI piszemy — do POROWNYWANIA. |
| `api_json(page, sciezka, baza)` | Czyta API WCHODZĄC na adres, zamiast wołać `fetch` ze strony. |
| `_nie_dluzej_niz(coro)` *(wewn.)* | Jedno wywolanie przegladarki z limitem czasu. |
| `ogranicz_czekanie_na_przegladarke()` | Nadaje limit czasu KAZDEMU wywolaniu Playwrighta w tym procesie. |
| `podlacz_sie()` | Podłącza się do Chrome'a, którego uruchomił i zalogował WŁAŚCICIEL. |
| `sprawdz_sesje()` | Czy Chrome właściciela jest zalogowany i co agent w nim widzi. |
| `sprawdz_serwer()` | Odpowiada na JEDNO pytanie: czy zapisana sesja żyje z adresu tego serwera. |
| `zaloguj()` | Otwiera prawdziwe okno przeglądarki i czeka, aż właściciel się zaloguje. |
| `rozpoznanie()` | Sprawdza, czy agent umie się poruszać po zalogowanym koncie. |
| `_plaskie(galaz)` *(wewn.)* | Rozwija gałąź wątku do płaskiej listy komentarzy. |
| `_kiedy(c)` *(wewn.)* | — |
| `ile_dzis_wystawione()` | Ile notek, komentarzy i polubien poszlo dzisiaj. |
| `statystyki_pozycji(pozycje)` | Pobiera statystyki NASZYCH tresci — jedna przegladarka na cala liste. |
| `_ludzie_z_zakladki_ze_stanem(page)` *(wewn.)* | Kto jest na tej zakladce ORAZ czy zakladke w ogole udalo sie odczytac. |
| `_ludzie_z_zakladki(page)` *(wewn.)* | Sama lista ludzi z zakladki. Dla wolajacych, ktorych stan nie obchodzi. |
| `_ludzie_gdy_wstana(page, sekund)` *(wewn.)* | Jak `_ludzie_z_zakladki_ze_stanem`, ale pusta lista dostaje czas. |
| `_opis_pustej_zakladki(page)` *(wewn.)* | Co stoi na pustej zakladce — same liczby, bez nazw osob. |
| `kto_nas_czyta(page)` | KTO nas obserwuje i subskrybuje — imiennie i z data. |
| `_puste_wbrew_licznikowi(kto, licznik)` *(wewn.)* | Grupy ODCZYTANE, ale puste, choc licznik profilu z tej chwili mowi inaczej. |
| `_scal_odczyty(pierwszy, drugi, puste_w_pierwszym)` *(wewn.)* | Po ponowieniu: dla kazdej grupy bierzemy lepszy z dwoch odczytow. |
| `zapisz_czytelnikow(page, licznik)` | Zrzut listy czytelnikow do pliku, jeden wiersz na wywolanie. |
| `kogo_obserwujemy()` | Kogo juz obserwujemy — Z DYSKU, BEZ SIECI. |
| `_zapisz_kogo_obserwujemy(pamiec)` *(wewn.)* | Nigdy nie przerywa dzialania — to pamiec pomocnicza, nie warunek pracy. |
| `zapamietaj_obserwowanego(uchwyt, host)` | Dopisuje JEDNEGO do pamieci — po udanej obserwacji albo po zastaniu |
| `czy_juz_obserwujemy(host, pamiec)` | Czy ten HOST wskazuje kogos, kogo juz obserwujemy. Bez sieci. |
| `odswiez_kogo_obserwujemy(page)` | Przepisuje pamiec ze strony `/@my/following`. Wymaga OTWARTEJ sesji. |
| `zapisz_wzrost_konta(profil)` | Ilu nas czyta DZISIAJ — jedna linia na pomiar, historia zostaje. |
| `_wiersze_zrodel(dane)` *(wewn.)* | Lista pozycji z odpowiedzi o zrodlach — niezaleznie od klucza. |
| `_cos_w_odpowiedzi(dane)` *(wewn.)* | Czy odpowiedz W OGOLE cos niesie — odroznia „pusto" od „nie wiem". |
| `_suma_pola(wiersze, *pola)` *(wewn.)* | Suma pierwszego istniejacego pola po wierszach. |
| `_z_miar(wezel, nazwy)` *(wewn.)* | Liczba z `metrics: [{"name": "Subscribers", "total": 5}, ...]`. |
| `_zapisy_wezla(wezel)` *(wewn.)* | Zapisy z jednej galezi — obojetne, w ktorym z dwoch ksztaltow przyszly. |
| `_z_totali(dane, nazwy)` *(wewn.)* | Liczba z pola `totals` — panel podaje je LISTA, nie slownikiem. |
| `_zapisy_ogolem(dane)` *(wewn.)* | Laczna liczba zapisow z drzewa `growth/sources`, albo `None`. |
| `_zapisy_per_notka(dane)` *(wewn.)* | {numer notki: zapisy} — z dowolnie zagniezdzonego drzewa. |
| `zapisz_zrodla_ruchu(page, dni)` | SKAD naprawde biora sie zapisy — tabela zrodel, jedna linia na odczyt. |
| `_artykuly_z_panelu(page, baza)` *(wewn.)* | Nasze artykuly razem ze statystykami — JEDNYM zapytaniem. |
| `nasze_pozycje_do_pomiaru(page, ile)` | Co wystawilismy i ma wlasny numer — czyli co da sie zmierzyc. |
| `dopisz_skutki()` | Dopisuje do dziennika, CO Z NASZYCH DZIALAN WYNIKLO. |
| `_przodkowie(komentarz)` *(wewn.)* | Numery przodkow z `ancestor_path`, od korzenia w dol. |
| `korzen_rozmowy(komentarz)` | Numer komentarza, ktory zaczal galaz, w ktorej stoi `komentarz`. |
| `nasze_odpowiedzi_w_rozmowie(komentarze, korzen, moje_id)` | Ile razy JUZ odpisalismy pod `korzen`. |
| `limit_rozmowy(rozmowca_id)` | Ile razy wolno nam odpisac w jednej rozmowie z ta osoba. |
| `_komentarze_galezi(page, komentarz, korzen, post, pamiec)` *(wewn.)* | Wszystkie komentarze galezi `korzen` — jedno zapytanie na galaz. |
| `odpowiedzi_na_nasze_komentarze(ile)` | Odpowiedzi na NASZE komentarze zostawione pod CUDZYMI tekstami. |
| `komentarze_pod_artykulami(ile)` | Cudze komentarze pod NASZYMI artykulami, na ktore nie odpisalismy. |
| `nieodpowiedziane(ile)` | Cudze odpowiedzi pod naszymi notkami, na które jeszcze nie odpisaliśmy. |
| `sluchaj_publikacji(page)` | Zbiera kody odpowiedzi na zapytania PUBLIKUJACE. |
| `id_z_odpowiedzi(odpowiedzi)` | Identyfikator notki, ktory Substack oddal przy zapisie. |
| `numer_naszej_notki(page, tekst, prob)` | Numer notki odczytany z NASZEGO PROFILU po jej tresci. |
| `potwierdz_notke(page, tekst, prob)` | Pyta Substacka, czy notka naprawdę wisi na naszym profilu. |
| `_autor_przy_przycisku(przycisk)` *(wewn.)* | Kto napisal wpis, przy ktorym stoi ten przycisk. |
| `_uchwyt_wezla(lokator)` *(wewn.)* | Uchwyt do KONKRETNEGO wezla DOM, albo None. Nie podnosi wyjatku. |
| `_stan_przycisku(uchwyt)` *(wewn.)* | Jak przycisk wyglada — wszystkie sygnaly naraz, sklejone w jeden napis. |
| `potwierdz_polubienie(uchwyt, przed)` | Czy przycisk po klknieciu wyglada inaczej niz przed nim. |
| `polub_w_kanale(ile, wyslij)` | Polubienia w kanale czytelnika. |
| `klik_mimo_zaslony(przycisk, nazwa, timeout)` | Klika normalnie, a gdy cos zaslania przycisk — wysyla zdarzenie wprost. |
| `_inna_strona(przed, teraz)` *(wewn.)* | Czy przegladarka zmienila STRONE, a nie tylko kotwice albo ukosnik. |
| `_tresc_pola(pole)` *(wewn.)* | Co NAPRAWDE stoi w polu — `innerText` albo `value`, bez zgadywania. |
| `oproznij_pole(page, pole, nazwa)` | Czysci pole do zera. Oddaje `True`, gdy naprawde jest puste. |
| `wpisz_w_puste_pole(page, pole, tekst, nazwa, timeout, klikaj)` | Czysci pole, pisze, sprawdza wynik. Oddaje to, co naprawde stoi w polu. |
| `konto_za_duze(handle)` | Czy konto przekracza sufit odbiorcow — SPRAWDZANE ZANIM ZAPLACIMY CZAS. |
| `_klik_na_profilu(handle, napisy, rodzaj, wyslij)` *(wewn.)* | Klika JEDEN konkretny przycisk na cudzym profilu — i tylko jego. |
| `_wybierz_darmowy_plan(page)` *(wewn.)* | Finish an explicitly free plan; never select a paid/default plan. |
| `pobierz_subskrybentow()` | Czyta liste subskrybentow z WLASNEGO panelu, wlasna sesja. |
| `zloz_wiersze_subskrybentow(surowe)` | Sklada wiersze z komorek tabeli panelu: adres, typ i data rozpoczecia. |
| `_wiersze_subskrybentow(page)` *(wewn.)* | Czyta komorki tabeli z panelu i oddaje je zlozone. |
| `_pozycje_menu(page)` *(wewn.)* | Teksty pozycji OTWARTEGO menu, w kolejnosci ekranu. Nic nie klika. |
| `_otworz_menu_profilu(page)` *(wewn.)* | Klika kolko „..." w naglowku profilu. Otwarcie menu nie zmienia stanu. |
| `potwierdz_obserwacje(page)` | Czy menu profilu mowi teraz, ze go OBSERWUJEMY. Otwiera menu i czyta. |
| `obserwuj_profil(handle, wyslij)` | Obserwuje cudzy profil — jego notki trafiaja do naszego kanalu. |
| `kogo_polecamy(page)` | Kogo nasza publikacja poleca — z API, nie z pamieci. |
| `polec_publikacje(fraza, powod, wyslij)` | Dodaje REKOMENDACJE publikacji. Domyslnie wypelnia i NIE zatwierdza. |
| `zasubskrybuj(handle, wyslij)` | Subskrybuje cudzy profil. Ląduje w skrzynce właściciela, więc wąsko. |
| `_esc(t)` *(wewn.)* | — |
| `_html_z_linkami(tekst)` *(wewn.)* | Render inline HTTP(S) Markdown links while escaping all source text. |
| `rozbierz_artykul(sciezka)` | Rozkłada plik artykułu na tytuł, podtytuł i treść jako HTML. |
| `wypelnij_artykul(page, artykul, obraz, obraz2, kotwica2)` | Wkłada tytuł, podtytuł, grafiki i treść do otwartego edytora. |
| `wstaw_przycisk_subskrypcji(page)` | Jeden przycisk subskrypcji, po ostatnim akapicie a przed źródłami. |
| `tresc_oswiadczenia()` | Oświadczenie „Jak to robię" — z pliku, nie z drugiej kopii w kodzie. |
| `ustaw_oswiadczenie_ai(wyslij)` | Ustawia stałe oświadczenie pokazywane każdemu, kto skanuje nas pod kątem AI. |
| `_komentarz_po_numerze(page, url_artykulu, nr)` *(wewn.)* | Ramka komentarza o tym numerze na otwartej stronie artykulu albo None. |
| `_przycisk_wysylki_odpowiedzi(page, pole)` *(wewn.)* | Przycisk, ktory WYSYLA odpowiedz z otwartego pola, a nie je otwiera. |
| `wystaw_odpowiedz_pod_artykulem(url_artykulu, autor, tekst, wyslij, nr_komentarza)` | Odpowiada pod KONKRETNYM komentarzem pod naszym artykułem. |
| `potwierdz_artykul(page, tytul)` | Pyta Substacka, czy artykuł naprawdę jest opublikowany. |
| `wylacz_wykrywanie_ai(page)` | Klika „Disable AI detection" na stronie ustawien publikacji. |
| `_domknij_publikacje_artykulu(page)` *(wewn.)* | Complete Substack's optional subscribe-button prompt after Send. |
| `_potwierdz_wysylke_artykulu(page, tytul)` *(wewn.)* | Retry reads, never the send; keep the editor open for a late prompt. |
| `wystaw_artykul(sciezka_md, sciezka_png, wyslij)` | Wystawia artykuł na Substacku. Domyślnie WYPEŁNIA i NIE WYSYŁA. |
| `_watek_z_paginacja(page, nid, stron)` *(wewn.)* | Caly watek notki — ze WSZYSTKICH stron, nie tylko z pierwszej. |
| `przycisk_wysylki(page, nazwy)` | Pierwszy WIDOCZNY przycisk o DOKLADNIE jednej z tych nazw: (przycisk, nazwa). |
| `potwierdz_odpowiedz(page, note_id, tekst)` | Pyta Substacka, czy nasza odpowiedź naprawdę jest w wątku — i KTORA. |
| `wystaw_odpowiedz(note_id, tekst, wyslij, kontekst, rodzaj)` | Odpowiada w watku — pod nasza notka albo w cudzej dyskusji. |
| `wystaw_notke(tekst, wyslij, typ, forma, model, eksperymenty)` | Wystawia notkę. Domyślnie WYPEŁNIA i NIE WYSYŁA. |
| `zapamietaj_platny_host(host, prawo)` | Host, ktory wprost mowi, ze komentowac moga tylko placacy. |
| `hosty_tylko_dla_placacych()` | Hosty, gdzie komentowac moga tylko placacy — do odsiania PRZED ocena. |
| `zapomnij_platny_host(host)` | Udany komentarz kasuje host z listy — wydawca mogl zmienic ustawienia. |
| `hosty_gdzie_komentarz_nie_wchodzi(min_prob, dni)` | Hosty, gdzie w ostatnich `dni` dniach probowalismy >=2 razy i ANI RAZ |
| `mozna_komentowac(url)` | Czy pod tym tekstem wolno nam w ogóle napisać. |
| `uchwyt_publikacji(host)` | Nazwa konta do obserwowania — z hosta albo, gdy trzeba, z API. |
| `juz_sie_odezwalismy(page, url)` | Czy JUZ napisalismy cokolwiek pod tym postem albo pod ta notka. |
| `bez_znacznikow(html)` | Sam tekst, bez HTML-a. Do promptu notki promujacej szlo 9000 znakow |
| `artykul_opublikowany(url)` | Czy artykul nadal wisi na naszej publikacji. None = nie da sie sprawdzic. |
| `potwierdz_adres_artykulu(page, tytul)` | Prawdziwy adres opublikowanego artykulu — od Substacka, nie z tytulu. |
| `potwierdz_komentarz(page, url, tekst)` | Pyta Substacka, czy komentarz naprawdę wisi — zamiast wierzyć kliknięciu. |
| `wystaw_komentarz(url, tekst, wyslij, kontekst)` | Wystawia komentarz pod cudzym postem. Domyślnie WYPEŁNIA i NIE WYSYŁA. |
| `read_pages(urls)` | Read sources with a deadline that also covers browser shutdown. |
| `_odcisk_notki(tekst)` *(wewn.)* | Odcisk cudzej notki — BEZ etykiety wieku, ktora zmienia sie co minute. |
| `kogo_juz_restackowalismy(dni)` | Autorzy podani dalej w ostatnich `dni` dniach. Z dziennika, bez sieci. |
| `restackuj_w_kanale(ile, decyzja, wyslij)` | Podaje dalej cudze notki z wlasnym zdaniem. |
| `w_rewirze(tekst)` | Czy cudza notka jest o tym, o czym pisze ta publikacja — po znakach niszy. |
| `_notka_przy_przycisku(przycisk)` *(wewn.)* | Tresc i autor notki, przy ktorej stoi ten przycisk. |
| `_tylko_jeden_wpis(tekst)` *(wewn.)* | Pierwszy wpis z kontenera, gdy mimo wszystko trafilo sie ich kilka. |

### `llm.py` — JEDYNA warstwa dostępu do modeli i liczenia kosztu

1308 wierszy, 24 funkcji na poziomie modułu, 4 klas

| funkcja | co robi |
|---|---|
| `_dostawca(model)` *(wewn.)* | Czyj to model. JEDNO miejsce, zeby nie rozjechalo sie z kontrola kluczy. |
| `_preflight(purpose, conn, run_id)` *(wewn.)* | Warunki, które decydują, czy wywołanie może się w ogóle udać. |
| `_powod_urwania(zdarzenie)` *(wewn.)* | POWOD urwania odpowiedzi, nie pierwsze 300 znakow calego zdarzenia. |
| `_narzedzie_wyszukiwania(model)` *(wewn.)* | Nazwa narzedzia wyszukiwania; ostrzega RAZ NA PROCES o braku wpisu. |
| `_cost(model, tokens_in, tokens_out, web_searches, cache_hit)` *(wewn.)* | — |
| `_log(purpose, model, tin, tout, searches, usd, verified)` *(wewn.)* | — |
| `_call_claude(purpose, system, user, web_search)` *(wewn.)* | — |
| `_call_deepseek_z_siecia(purpose, system, user)` *(wewn.)* | DeepSeek z wyszukiwaniem przez endpoint zgodny z API Anthropic. |
| `_call_deepseek_responses(purpose, system, user)` *(wewn.)* | DeepSeek przez /responses z server-side `web_search`. |
| `_call_openai_responses(purpose, system, user)` *(wewn.)* | OpenAI przez `/responses`. Ten sam ksztalt zadania, co DeepSeek. |
| `_deepseek_pick_from_urls(purpose, system, user, urls)` *(wewn.)* | Reconstruct a search result with the ordinary streamed, billed transport. |
| `_read_search_sources(urls)` *(wewn.)* | Recover evidence from already-found public URLs, without another search. |
| `_call_deepseek(purpose, system, user)` *(wewn.)* | — |
| `przejsciowy(exc)` | Czy ten błąd ma szansę minąć sam. |
| `_reserve_attempt(conn, run_id, purpose, system, user, web_search, operation, attempt_no, max_tokens)` *(wewn.)* | — |
| `_settle_attempt(conn, call_id, state, model, started, ok, exc)` *(wewn.)* | — |
| `image_output_price()` | — |
| `call(purpose, system, user)` | — |
| `_multipart(pola, pliki)` *(wewn.)* | Cialo `multipart/form-data` — bez zewnetrznej biblioteki. |
| `obraz(opis)` | — |
| `_settle_image(conn, call_id, data, ok, error)` *(wewn.)* | — |
| `_obiekty_json(tekst)` *(wewn.)* | Kolejne ZBILANSOWANE obiekty JSON w tekscie, od lewej. |
| `ratuj_json(purpose, tekst, ksztalt)` | Drugie podejście do odpowiedzi, która nie zawierała JSON-a. |
| `parse_json(text)` | Wyciąga obiekt JSON z odpowiedzi modelu. |

### `gates.py` — bramki jakości; żadna nie blokuje

684 wierszy, 19 funkcji na poziomie modułu, 0 klas

| funkcja | co robi |
|---|---|
| `_digit_tokens(text)` *(wewn.)* | — |
| `_niepobrane(card)` *(wewn.)* | Twierdzenia oznaczone `not_fetched` — dolozone, nie wyciagniete. |
| `_korpus_pobranych(card)` *(wewn.)* | Liczby z materialu, ktory NAPRAWDE pobralismy. |
| `numbers_outside_corpus(body, card)` | Liczby w tekście, których nie ma nigdzie w POBRANYM materiale. |
| `deterministic_floors(body, card, poprzednie)` | Podłogi bez modelu: 0 USD, milisekundy, zero wywołań. |
| `_akapity(body)` *(wewn.)* | — |
| `zastrzezenia(body)` | Zastrzezenia w pierwszej osobie. Budzet: jedno na tekst. |
| `zakazane_otwarcie(body)` | Pierwsze zdanie, jesli kaze czytelnikowi isc cos obejrzec. |
| `statystyki_bez_zrodla(body)` | Zdania, ktore niosa liczbe i udaja, ze maja na nia zrodlo. |
| `niewiadome_na_koncu(body)` | Zbiorczy akapit o niewiadomych w ostatniej trzeciej tekstu. |
| `odcisk_formy(body)` | Zgrubny szkielet tekstu — do porownania z poprzednimi, nie do oceny. |
| `powtorzona_forma(body, poprzednie, prog)` | Czy ten tekst ma ksztalt ktoregos z poprzednich. |
| `uwagi_z_formy(obserwacja, body)` | Zamienia obserwacje modelu w uwagi. MODEL OBSERWUJE, KOD ROZSTRZYGA. |
| `pozycja_w_tekscie(cytat, body)` | Gdzie w tekście stoi ten cytat, jako ułamek długości. Informacja, nie ocena. |
| `szerokosc_podstawy(card)` | Na ilu ODREBNYCH serwisach stoja potwierdzone twierdzenia. |
| `frazy_z_instrukcji(body, dlugosc)` | Czy pisarz wklein do tekstu wlasne polecenie. |
| `verdict(findings)` | Artykuł powstaje ZAWSZE. Decyzja właściciela z 2026-08-15. |
| `zapowiedziany_akapit_granic(body)` | Czy akapit o granicach zaczyna sie od zdania o samym sobie. |
| `artefakty_w_tekscie(body)` | Co w tym tekscie wyglada na blad programu, a nie na zdanie autora. |

### `db.py` — schemat i zapis

409 wierszy, 15 funkcji na poziomie modułu, 1 klas

| funkcja | co robi |
|---|---|
| `kanal(nazwa)` | Na czas bloku kazde zapisane wywolanie dostaje `akcja = nazwa`. |
| `now()` | — |
| `_odmow_produkcji(db_path)` *(wewn.)* | GLOSNA odmowa: wyjatek, nie ciche pominiecie. |
| `connect(path)` | Otwiera bazę i zakłada schemat, jeśli go nie ma. |
| `_dopisz_brakujace_kolumny(conn)` *(wewn.)* | — |
| `start_run(conn, stage, tryb)` | Nowy przebieg. `tryb` to „produkcja" albo „test". |
| `tryb_przebiegu(conn, run_id)` | Tor, do ktorego nalezy przebieg. Bez przebiegu — produkcja. |
| `finish_run(conn, run_id, status, stage, note)` | — |
| `record_call(conn, **fields)` | Zapisuje wywołanie, wstawiając TYLKO te kolumny, które ktoś podał. |
| `budget_used(conn)` | Known spend plus outstanding/unknown reservations, counted only once. |
| `available_budget(conn, run_id)` | — |
| `start_attempt(conn, **fields)` | Caller holds BEGIN IMMEDIATE while checking and reserving the budget. |
| `finish_attempt(conn, call_id, **fields)` | — |
| `spent_usd(conn, since_prefix, tryb)` | Suma kosztów od znacznika czasu zaczynającego się danym prefiksem. |
| `recent_domains(conn, limit)` | Domeny z ostatnich N artykułów — wejście do reguły różnorodności. |

### `jezyki.py` — wzorce bramek zalezne od jezyka; przy jezyku bez wzorcow bramka jest JAWNIE wylaczona zamiast cicho nic nie lapac

342 wierszy, 5 funkcji na poziomie modułu, 0 klas

| funkcja | co robi |
|---|---|
| `_ostrzez(jezyk, czego_brak)` *(wewn.)* | Raz na proces, ale GLOSNO. Cicha bramka jest gorsza od jej braku. |
| `wzorzec(nazwa, jezyk)` | Skompilowany wzorzec bramki dla tego jezyka. Brak = jawnie wylaczona. |
| `frazy(nazwa, jezyk)` | Lista fraz dla tego jezyka. Brak = pusta lista i glosne ostrzezenie. |
| `znane_jezyki()` | — |
| `brakujace(jezyk)` | Czego brakuje temu jezykowi wobec angielskiego. Pusta lista = komplet. |

### `konfiguracja.py` — wczytanie `konfiguracja.toml` — jeden plik zamiast edycji w kilkudziesieciu miejscach; nie podejmuje decyzji, tylko podaje wartosci do `config.py`

1088 wierszy, 48 funkcji na poziomie modułu, 1 klas

| funkcja | co robi |
|---|---|
| `_napis(v, gdzie)` *(wewn.)* | — |
| `_napis_moze_pusty(v, gdzie)` *(wewn.)* | Napis, ktory WOLNO zostawic pusty. |
| `_data_albo_pusto(v, gdzie)` *(wewn.)* | Dzien w postaci RRRR-MM-DD albo pusty napis znaczacy „nigdy". |
| `_liczba(v, gdzie)` *(wewn.)* | — |
| `_kwota(v, gdzie)` *(wewn.)* | Kwota w USD: skonczona i nieujemna. Ujemny sufit przechodzil (T05). |
| `_calkowita_nieujemna(v, gdzie)` *(wewn.)* | Licznosc: ile czego. Zero jest poprawne i znaczy „wylaczone". |
| `_calkowita_dodatnia(v, gdzie)` *(wewn.)* | Licznosc, ktora nie ma sensu jako zero (przebiegi na dobe). |
| `_prawda(v, gdzie)` *(wewn.)* | — |
| `_strefa(v, gdzie)` *(wewn.)* | Nazwa strefy IANA, ktora NAPRAWDE istnieje w bazie stref. |
| `_sekwencja_napisow(v)` *(wewn.)* | Lista albo krotka napisow — ale NIE sam napis. |
| `_lista_napisow(v, gdzie)` *(wewn.)* | — |
| `_lista_napisow_moze_pusta(v, gdzie)` *(wewn.)* | Lista napisow, w ktorej PUSTA jest poprawna odpowiedzia. |
| `_widelki(v, gdzie)` *(wewn.)* | Zakres [od, do] nieujemnych liczb calkowitych. `[0, 0]` wylacza dzialanie. |
| `_godziny(v, gdzie)` *(wewn.)* | Para godzin doby [od, do] w zakresie 0-24. Godzina 98 przechodzila (T05). |
| `_godzina_utc(v, gdzie)` *(wewn.)* | Godzina zegara `HH:MM` w UTC — postac, ktora rozumie `OnCalendar=`. |
| `_lista_godzin_utc(v, gdzie)` *(wewn.)* | Niepusta lista godzin `HH:MM` bez powtorzen, w kolejnosci doby. |
| `_dzien_tygodnia(v, gdzie)` *(wewn.)* | — |
| `_lista_dni_tygodnia(v, gdzie)` *(wewn.)* | Lista dni tygodnia; pusta znaczy „bez artykulow". |
| `_dzien_albo_pusto(v, gdzie)` *(wewn.)* | Jeden dzien tygodnia albo pusty napis (= wylaczone). |
| `_repo_github(v, gdzie)` *(wewn.)* | `wlasciciel/nazwa` publicznego repozytorium GitHuba; pusty napis wylacza. |
| `_lista_wzorcow(v, gdzie)` *(wewn.)* | Lista wyrazen regularnych, pusta dozwolona. Zly wzorzec ma wyjsc TU, nie w nocy. |
| `_lista_dni_miesiaca(v, gdzie)` *(wewn.)* | Days 1..28 exist in every month; duplicates are configuration errors. |
| `_sciezka(v, gdzie)` *(wewn.)* | Sciezka do pliku wzgledem korzenia repozytorium (albo bezwzgledna). |
| `_sciezka_moze_pusta(v, gdzie)` *(wewn.)* | — |
| `_slownik_list(v, gdzie)` *(wewn.)* | Tablica `klucz = [napisy]`. Pusta lista jest DOZWOLONA i coś znaczy. |
| `_slownik_napisow(v, gdzie)` *(wewn.)* | — |
| `_slownik_adresow(v, gdzie)` *(wewn.)* | Nazwa -> adres kanalu RSS/Atom. Adres musi byc http(s), bez bialych znakow. |
| `_lista_domen(v, gdzie)` *(wewn.)* | Lista hostow (bez schematu i sciezki), pusta dozwolona. |
| `_slownik_miesiecy(v, gdzie)` *(wewn.)* | Tablica `"1".."12" = napis` (klucze TOML sa napisami). Pusta dozwolona. |
| `sciezka(agent_dir)` | — |
| `splaszcz(dane, nazwa)` | `{"temat": {"nisza": ...}}` na `{"temat.nisza": ...}` — jeden poziom. |
| `sprawdz_plaskie(plaskie, nazwa)` | Nieznane pole to blad; kazde znane przechodzi przez swoj walidator. |
| `wczytaj_tekst(tekst, nazwa)` | Surowy TOML (napis) -> zwalidowane pola plaskie. Wymaga Pythona 3.11. |
| `wczytaj(plik)` | Surowa zawartosc pliku, sprawdzona co do ksztaltu. Brak pliku = pusto. |
| `zdjecie(cfg)` | Kopia stalych konta z modulu `config`, do pozniejszego przywrocenia. |
| `przywroc(cfg, zdj)` | Przywraca stan ze `zdjecie`. Slowniki W MIEJSCU, bo inne moduly trzymaja |
| `_rozloz_godziny(ile, baza)` *(wewn.)* | Godziny zegara dla `ile` przebiegow, gdy preset podal tylko liczbe. |
| `konto_ze_srodowiska(cfg, srodowisko)` | Nadpisuje uchwyt i marke wartosciami ze srodowiska. Oddaje nazwy nadpisanych stalych. |
| `uchwyt_konta(pola, srodowisko)` | Uchwyt, ktory NAPRAWDE bedzie uzyty: ze srodowiska, a gdy go tam nie ma — z presetu. |
| `placeholder_konta(uchwyt, marka)` | Co w koncie jest jeszcze placeholderem (pusta lista = konto gotowe). |
| `_sciezka_w_repo(cfg, napis)` *(wewn.)* | Bezwzgledna jak jest; `repo:x` i zwykla wzgledna — od korzenia repozytorium. |
| `_plan(dane, cfg)` *(wewn.)* | Co przestawic — policzone W CALOSCI, zanim cokolwiek zostanie zapisane. |
| `zastosuj(dane, cfg)` | Wklada wartosci do modulu `config`. Oddaje liste tego, co przestawiono. |
| `on_calendar_agenta(godziny)` | Zegar rutyny dnia: jedna linia na godzine UTC. |
| `on_calendar_artykulu(dni, godzina, ile, dni_miesiaca)` | Zegar artykulu: CODZIENNIE o `godzina`, gdy plan ma artykuly; pusta lista, gdy nie ma. |
| `_toml_napis(v)` *(wewn.)* | Napis w cudzyslowie z ucieczkami. Nowa linia w niszy dawala plik, ktorego |
| `toml_wartosc(v)` | — |
| `zapisz_toml(dane, naglowek, sekcje_dodatkowe)` | Pola plaskie -> tekst TOML. `sekcje_dodatkowe` (np. `[preset]`) ida na poczatek. |

### `preset.py` — preset: caly opis redakcji w jednym pliku, podlaczany i odlaczany jednym poleceniem; odcisk, osobna instancja danych, brama na wejsciu `run.py`

1147 wierszy, 40 funkcji na poziomie modułu, 4 klas

| funkcja | co robi |
|---|---|
| `korzen(agent_dir)` | — |
| `katalog_presetow(agent_dir)` | — |
| `katalog_instancji(agent_dir)` | — |
| `wskaznik(agent_dir)` | — |
| `_wzgledna(p, baza)` *(wewn.)* | Sciezka wzgledem `baza` (posix), a gdy lezy poza nia — bezwzgledna. |
| `_bezwzgledna(napis, baza)` *(wewn.)* | — |
| `plik_presetu(sciezka)` | Katalog presetu -> jego `preset.toml`; plik -> ten plik. |
| `_kanoniczne(x)` *(wewn.)* | — |
| `odcisk(pola, schema, bloki, zasoby)` | SHA-256 pol, blokow I ZASOBOW STYLU. |
| `_wczytaj_bloki(katalog)` *(wewn.)* | `prompty/<blok>.md` z katalogu presetu; tylko znane nazwy, tylko niepuste. |
| `_rozwiaz_sciezki(pola, katalog)` *(wewn.)* | Sciezki stylu wzgledem KATALOGU PRESETU, gdy tam leza; inaczej wzgledem repo. |
| `_zasoby_kartridza(pola, katalog)` *(wewn.)* | Skroty plikow stylu lezacych W KATALOGU presetu: {sciezka wzgledna: sha256}. |
| `wczytaj_tekst(tekst, nazwa_pliku, plik, katalog)` | Tekst TOML presetu -> `Preset`. Kazdy blad to `BladPresetu`. |
| `wczytaj(sciezka)` | Preset z katalogu (`presety/<nazwa>/`) albo z pojedynczego pliku. |
| `proba_konfiguracji(cfg, baza)` | Kopia stalych `config` do bezpiecznego przymierzenia presetu. |
| `rozwiaz(preset, cfg, baza, srodowisko)` | Preset przymierzony na kopii: (kopia po zastosowaniu, meldunki). |
| `_bez_domyslnego_korpusu(preset, cfg)` *(wewn.)* | Pusty `styl.korpus` w kartridzu znaczy BRAK korpusu, nie „ten z katalogu silnika". |
| `pochodzenie(preset, cfg, baza)` | Skad kazda stala konta bierze wartosc: „preset" albo „silnik". |
| `_dostawcy_tekstu()` *(wewn.)* | Lista z `llm`, zeby walidator nie mial wlasnej, rozjezdzajacej sie kopii. |
| `_dostawca(model)` *(wewn.)* | Dostawca po prefiksie — TA SAMA regula co `llm._dostawca`. |
| `_napisy(x)` *(wewn.)* | Wszystkie napisy w zagniezdzonej wartosci. |
| `sprawdz(preset, cfg, baza, srodowisko, do_aktywacji)` | Reguly PONAD ksztaltem pol. Oddaje (bledy, uwagi). Zero sieci, zero modeli. |
| `zastosuj(preset, cfg, baza)` | Neutralna baza, potem pola i bloki presetu. Oddaje meldunki `konfiguracja.zastosuj`. |
| `_zapisz_atomowo(plik, tekst)` *(wewn.)* | — |
| `_teraz()` *(wewn.)* | — |
| `_dopisz_do_dziennika(katalog, wpis)` *(wewn.)* | Dziennik aktywacji instancji; oddaje numer TEJ aktywacji. |
| `czytaj_wskaznik(agent_dir)` | Surowa tresc wskaznika (bez wczytywania presetu) albo None. |
| `aktywacja(agent_dir, srodowisko)` | Co jest podlaczone. `None` = nic. Zly wskaznik albo zmieniony preset = wyjatek. |
| `podlacz(sciezka, agent_dir, cfg, baza, instancja, srodowisko, przejmij)` | Sprawdza preset W CALOSCI i dopiero potem atomowo przelacza wskaznik. |
| `wlasciciel(katalog)` | Manifest wlasciciela katalogu instancji albo None, gdy katalog jest nowy. |
| `_sprawdz_wlasciciela(katalog, preset, przejmij, uchwyt)` *(wewn.)* | Instancja nalezy do JEDNEJ redakcji: tego presetu i tego konta. |
| `odlacz(agent_dir)` | Usuwa wskaznik. Oddaje jego tresc (co bylo podlaczone) albo None. |
| `wymagaj_aktywnego(cfg, co)` | Brama na wejsciu `run.py` i `artykul_z_puli.py`: bez presetu nie ma pracy. |
| `tylko_podglad(cfg)` | Aktywacja ze zmiennej AGENT_V2_PRESET to podglad: bez platnych wywolan i publikacji. |
| `aktywacja_nadal_wazna(cfg)` | Pusty napis, gdy aktywacja z pamieci procesu nadal stoi we wskazniku; inaczej powod. |
| `lista(agent_dir)` | Presety w `presety/`: katalogi z `preset.toml` i pojedyncze pliki `.toml`. |
| `nazwa_z_pliku(plik)` | Nazwa presetu z jego polozenia: katalog albo nazwa pliku. |
| `znajdz(nazwa, agent_dir)` | Preset po nazwie (katalog przed plikiem) albo po sciezce. |
| `z_konfiguracji(tekst_toml, nazwa, opis)` | Stary `konfiguracja.toml` -> tekst presetu (naglowek + oryginal, z komentarzami). |
| `eksportuj(preset)` | Preset w postaci znormalizowanej (te same pola, ten sam odcisk po wczytaniu). |

### `kanal.py` — pamięć o cudzych publikacjach

399 wierszy, 13 funkcji na poziomie modułu, 0 klas

| funkcja | co robi |
|---|---|
| `_historia()` *(wewn.)* | — |
| `zapamietaj_komentarz(post)` | Odnotowuje, u kogo dzis komentowalismy. |
| `klucz_publikacji(post)` | Kim jest autor posta. Z ADRESU, bo nazwa publikacji bywa pusta w kanale. |
| `_wiek_minut(data)` *(wewn.)* | — |
| `_za_swiezy(post, widelki)` *(wewn.)* | Czy post jest na tyle swiezy, ze komentarz wygladalby jak czujka bota. |
| `_za_stary(post)` *(wewn.)* | Cel starszy niz `config.MAKS_WIEK_CELU_DNI` — rozmowa juz sie skonczyla. |
| `wartosc_celu(x)` | Klucz sortowania celow: WCZESNIE przed GLOSNO. |
| `_za_niedawno_u_nich(post)` *(wewn.)* | Czy komentowalismy u tej publikacji w ostatnich dniach. |
| `nasz_cel(kandydat)` | Czy ten cel jest NASZ — po adresie ALBO po uchwycie autora. |
| `nasz_adres(url)` | Czy ten adres wskazuje na NASZA publikacje. |
| `posty_z_kanalu(ile)` | Ostatnie posty z kanalu czytelnika, z liczba komentarzy i reakcji. |
| `notki_z_kanalu(ile)` | Cudze notki, pod ktorymi mozna wejsc w dyskusje. |
| `szukaj_nowych(ile)` | Szuka NOWYCH kont wyszukiwarka Substacka, poza naszym kregiem. |

### `alarm.py` — kontrola sesji, zdrowia i alarm do właściciela

1204 wierszy, 30 funkcji na poziomie modułu, 0 klas

| funkcja | co robi |
|---|---|
| `_ustawienia()` *(wewn.)* | — |
| `skonfigurowany()` | — |
| `_ostatnio(klucz)` *(wewn.)* | — |
| `_zapisz(klucz)` *(wewn.)* | — |
| `_do_pliku(klucz, temat, tresc, poczta)` *(wewn.)* | Dopisuje alarm do dziennika na dysku. Nigdy nie rzuca. |
| `ostatnie_alarmy(dni)` | Alarmy z ostatnich `dni` dni, od najnowszego. |
| `pokaz_alarmy(dni)` | Wypisuje alarmy z ostatnich dni — kanal dla czlowieka bez poczty. |
| `wyslij(klucz, temat, tresc)` | Wysyła alarm. `klucz` identyfikuje RODZAJ problemu, nie pojedynczy wypadek. |
| `brak_presetu()` | Silnik bez podlaczonego presetu ODMAWIA startu z zegara — to ma byc alarm, nie cisza. |
| `konto_placeholder()` | Konto instalacji nadal jest placeholderem — bot sprawdzalby profil „your-handle". |
| `artykul_zalegly()` | Czy gotowy artykul lezy na dysku niewystawiony dluzej niz dobe. |
| `sprawdz_sesje_i_ostrzez()` | Pilnuje jedynej rzeczy, która zatrzymuje agenta bez żadnego błędu. |
| `sprawdz_przebiegi_i_ostrzez(ile)` | Alarmuje, gdy agent pada raz za razem. |
| `max_dzialan_dziennie()` | Ile dzialan na dobe uznajemy jeszcze za normalne. |
| `_polaczenie()` *(wewn.)* | — |
| `cisza()` | Czy agent w ogole cos ostatnio zrobil. |
| `zawieszone()` | Przebiegi, ktore zostaly w stanie RUNNING na zawsze. |
| `dysk()` | — |
| `_chwila_wpisu(tekst)` *(wewn.)* | Znacznik czasu wpisu dziennika jako moment w UTC, albo None. |
| `nadaktywnosc()` | Czy agent nie zapetlil sie i nie zasypuje Substacka. |
| `koszt()` | Czy zblizamy sie do sufitu — dziennego ALBO miesiecznego. |
| `wolumeny()` | Czy agent robi tyle, ile deklaruje — czy tylko wyglada, ze robi. |
| `powtorki()` | Czy agent nie zaczal pisac wciaz tego samego. |
| `kopia_subskrybentow()` | Czy istnieje AKTUALNA kopia listy subskrybentow. |
| `pomiar_wzajemnosci()` | Czy nadal mamy z czego liczyc, kto sie odwzajemnia. |
| `wydarzenie_bez_pokrycia()` | Wydarzenie odhaczone jako obsluzone, a w tresci ani slowa o nim. |
| `bank_bez_tematow()` | Czy w banku zostalo dosc ROZNYCH tematow na dzisiejsze notki. |
| `sprawdz_wszystko()` | Uruchamia komplet kontroli i alarmuje o tym, co znalazl. |
| `przeglad(dni)` | Co agent NAPRAWDE zrobil przez ostatnie dni i gdzie sie pomylil. |
| `_co_z_tego_wyszlo(wpisy)` *(wewn.)* | Czy nasze dzialania w ogole wracaja — i ktore z nich. |

### `style.py` — korpus stylu dla pisarza

225 wierszy, 9 funkcji na poziomie modułu, 1 klas

| funkcja | co robi |
|---|---|
| `_plik_przypiec()` *(wewn.)* | — |
| `_sha256(text)` *(wewn.)* | — |
| `split_paragraphs(raw)` | Deterministyczny podział na akapity; styl końca linii nie zmienia numeracji. |
| `bajty_kanoniczne(raw)` | Bajty korpusu niezależne od tego, jak git zmaterializował plik. |
| `wczytaj_przypiecia()` | Przypięcia korpusu z pliku obok niego. Brak pliku = czytelny błąd. |
| `load_examples()` | Zwraca zatwierdzone fragmenty stylu albo rzuca, jeśli korpus się nie zgadza. |
| `przyklady_albo_pusto()` | Fragmenty stylu — albo pusta lista, gdy preset nie wymaga korpusu. |
| `load_profiles()` | Profil pozytywny i negatywny stylu artykułu — z plikow wskazanych przez preset. |
| `_z_marka(tekst)` *(wewn.)* | Podstawia `{marka}` w profilu stylu. Profil bez pola zostaje bez zmian. |

### `kopia_subskrybentow.py` — kopia jedynego aktywa, którego nie da się odtworzyć

209 wierszy, 4 funkcji na poziomie modułu, 0 klas

| funkcja | co robi |
|---|---|
| `_wierszy(tekst)` *(wewn.)* | — |
| `_to_lista_subskrybentow(tekst)` *(wewn.)* | Czy to naprawde eksport listy, a nie przypadkowy plik albo strona HTML. |
| `pobierz_z_panelu()` | Sciaga liste z wlasnego panelu i zapisuje ja jako CSV do `przychodzace/`. |
| `main()` | — |

### `config.py` — wszystkie liczby i decyzje w jednym miejscu (patrz ZAŁĄCZNIK B)

4108 wierszy, 45 funkcji na poziomie modułu, 0 klas

| funkcja | co robi |
|---|---|
| `_korpus_stylu()` *(wewn.)* | — |
| `_env(name, default)` *(wewn.)* | — |
| `napraw_role_wyszukiwania(cfg)` | Rola z wyszukiwarka na modelu bez wyszukiwarki dostaje `MODEL_WYSZUKIWARKI`. |
| `stawka_deepseek(model, kiedy)` | Stawka DeepSeeka z uwzglednieniem pory doby po wejsciu nowej taryfy. |
| `pora_na_publikacje(kiedy)` | Czy teraz wolno wystawiac NOTKI — wg zegara CZYTELNIKOW, nie serwera. |
| `w_szczycie(kiedy)` | Czy teraz obowiazuje droga taryfa. |
| `narzedzie_wyszukiwania(model)` | Nazwa narzedzia wyszukiwania i ewentualne ostrzezenie. |
| `_dzis_utc()` *(wewn.)* | Dzisiejszy dzien UTC. Funkcja, nie stala — proces moze przejsc polnoc. |
| `sufit_dnia(dzien)` | Sufit obowiazujacy W TYM DNIU, nie dzisiaj. |
| `kotwica_dlugosci(glebokosc, persona)` | Zdanie kalibrujace dlugosc, dobrane do ilosci materialu. |
| `dlugosc_dla(glebokosc)` | Ile slow ma miec artykul o tej glebokosci. |
| `_tokens_for(chars)` *(wewn.)* | — |
| `dlugosc_notki(typ)` | Przedział słów dla tego typu notki. Nieznany typ dostaje całe pasmo. |
| `losowa_postawa()` | Ktora postawa dla TEGO komentarza. Wagi, nie rownomiernie. |
| `otwarcia_dla_postawy(postawa)` | Otwarcia, ktore ta postawa ma jak wykonac. |
| `losowe_otwarcie(postawa)` | — |
| `losowa_dlugosc()` | Ile slow ma miec ta konkretna wypowiedz. |
| `formy_dla_typu(typ)` | Formy, ktore ten typ notki ma czym wypelnic. |
| `losowy_ksztalt_mysli()` | Ktory ksztalt dostaje ta MYSL. Losowany, bo wybor zbiega do stalej. |
| `normy_dzienne()` | Ile czego POWINNO wychodzic dziennie — srodek widelek. |
| `_cisza_z_hasza(dzien)` *(wewn.)* | — |
| `cichy_dzien(kiedy)` | Czy dzis nie nadajemy. Ta sama odpowiedz przez caly dzien. |
| `dzis_dzien_artykulu(kiedy)` | Czy dzis (UTC) jest dzien artykulu wedlug harmonogramu presetu. |
| `ostatni_dzien_planu(kiedy)` | Ostatni dzien artykulu z planu, ktory juz nastal (dzis albo wczesniej). |
| `zegar_agenta_on_calendar()` | Linie `OnCalendar=` zegara rutyny dnia, z harmonogramu presetu. |
| `zegar_artykulu_on_calendar()` | Linie `OnCalendar=` zegara artykulu; pusta lista, gdy artykulow nie ma. |
| `sufit_wyjscia(purpose, model)` | Sufit wyjscia dla TEGO modelu, nie dla nazwy etapu. |
| `timeout_for(max_tokens)` | Termin w sekundach, który realnie pokrywa podany sufit tokenów. |
| `_znacznik_klienta(marka)` *(wewn.)* | — |
| `tylko_dla_wlasciciela(sciezka)` | Prawa 0600 na tym pliku — a gdzie sie nie da, MOWI o tym raz. |
| `otworz_tylko_dla_wlasciciela(sciezka, tryb)` | Otwiera plik do zapisu TWORZAC GO od razu z prawami 0600. |
| `pytanie_o_stan_dziedziny()` | O co pytamy, sprawdzajac stan dziedziny. |
| `usluga_agenta()` | Nazwa pliku uslugi, ktora uruchamia dzien agenta — po TRESCI, nie nazwie. |
| `zegar_agenta()` | Sciezka do jednostki zegara agenta albo None. |
| `_naglowek_klienta()` *(wewn.)* | Naglowek User-Agent zlozony z BIEZACEJ nazwy marki. |
| `_w_darmowym_tescie()` *(wewn.)* | Czy uruchomiony program to test, ktory NIE MA prawa placic. |
| `pod_produkcyjnymi_danymi(sciezka)` | Czy ta sciezka lezy w PRAWDZIWYM katalogu danych (takze w podkatalogu). |
| `_moduly_projektu()` *(wewn.)* | Zaimportowane moduly z `agent-v2/`, bez samych testow. |
| `uzyj_katalogu_danych(katalog, utworz)` | Przestawia `DATA_DIR` I KOMPLET sciezek z niego policzonych. |
| `przywroc_katalog_danych(zdjecie)` | Cofa `uzyj_katalogu_danych`. Bez tego nastepny test dziedziczy podmiane. |
| `losowy_ruch_koncowy()` | Czym konczy sie TEN artykul. Rowne szanse, bez powtarzania formuly. |
| `losowa_liczba_paraleli(glebokosc, dostepne)` | Ile paraleli w drugim akcie. Krotki artykul nigdy nie bierze trzech, |
| `losowe_generatory(ile)` | Ktore wzorce w tym przebiegu. Ten sam generator dwa dni z rzedu daje |
| `co_teraz_w_reku(kiedy, kalendarz)` | Rzeczy, ktorych czytelnik dotyka wlasnie teraz. |
| `_aktywacja_przy_starcie()` *(wewn.)* | — |

### `statystyki.py` — co przyniosła każda pozycja: wejścia, reakcje, subskrypcje

532 wierszy, 10 funkcji na poziomie modułu, 0 klas

| funkcja | co robi |
|---|---|
| `_liczba(x)` *(wewn.)* | Cokolwiek z API -> int. Nigdy nie rzuca. |
| `_karty(dane)` *(wewn.)* | `cards` -> {cardId: karta}. Odporne na `cards` = None i wpisy bez id. |
| `_pozycje(karta)` *(wewn.)* | `items` listCarda -> {tytul: liczba}, w kolejnosci z API. |
| `_suma(karta)` *(wewn.)* | Liczba zbiorcza z karty: `value`, `count`, `total`, naglowek, suma pozycji. |
| `z_kart(dane)` | Odpowiedz `/api/v1/note_stats/c-{ID}` -> plaski rekord o stalych kluczach. |
| `_plik()` *(wewn.)* | Sciezka liczona przy KAZDYM wywolaniu, nie raz przy imporcie. |
| `zapisz(rodzaj, identyfikator, rekord, tekst)` | Dopisuje JEDEN pomiar. Nigdy nie przerywa dzialania agenta. |
| `wczytaj(rodzaj)` | Wszystkie pomiary z pliku, w kolejnosci zapisu. Uszkodzone linie pomija. |
| `najnowsze_per_pozycja(rodzaj)` | {identyfikator: ostatni pomiar}. To sie czyta przy raporcie. |
| `podsumowanie(rodzaj)` | Sumy i srednie PO POZYCJACH, nie po pomiarach. |

### `bramki.py` — co może zatrzymać treść — wyliczone z drzewa składni, nie spisane z pamięci

316 wierszy, 9 funkcji na poziomie modułu, 0 klas

| funkcja | co robi |
|---|---|
| `_moduly_agenta()` *(wewn.)* | Wszystkie moduly agenta, alfabetycznie. Bez testow i bez tego pliku. |
| `wystawienia_bez_pokrycia()` | Nazwy z `WYSTAWIENIA`, ktorych nie ma w zadnym module agenta. |
| `_zrodlo(nazwa)` *(wewn.)* | — |
| `_komentarz_nad(linie, nr, ile)` *(wewn.)* | Ostatnia linia komentarza nad wskazanym wierszem — zwykle uzasadnienie. |
| `_rodzic_funkcji(drzewo)` *(wewn.)* | Mapa: numer wiersza -> nazwa funkcji, w ktorej ten wiersz lezy. |
| `wstrzymania_publikacji(pelne)` | Kazde miejsce, ktore ustawia `safe_to_post` na falsz. |
| `warunki_przed_wystawieniem(pelne)` | Kazde wystawienie tresci i warunki, pod ktorymi stoi. |
| `przerwania_w_petlach()` | `continue` i `return` w petlach po kandydatach — czyli „ten odpada". |
| `raport(pelne)` | — |

### `raport_statystyk.py` — te same dane w tabeli dla człowieka

311 wierszy, 5 funkcji na poziomie modułu, 0 klas

| funkcja | co robi |
|---|---|
| `_skrot(tekst, ile)` *(wewn.)* | — |
| `_mediana(liczby)` *(wewn.)* | — |
| `dwie_epoki(najnowsze)` | Epoka SPRZED zmiany tematu osobno, epoka PO niej osobno. |
| `wzrost_konta()` | Ilu nas czyta i czy tego przybywa. |
| `main()` | — |

### `korpus_kanalow.py` — o czym mówi się w tym tygodniu — zaczyn tematów, nigdy źródło

653 wierszy, 14 funkcji na poziomie modułu, 0 klas

| funkcja | co robi |
|---|---|
| `oczysc(tytul)` | Zdejmuje obietnice, zostawia zdarzenie. |
| `_kandydaci(pozycje)` *(wewn.)* | (kanal, surowy tytul, data RRRR-MM-DD, url, skrot) -> kandydaci. Wspolne dla |
| `przetworz(wpisy)` | (nazwa_kanalu, element Atom z YouTube) -> kandydaci. Czysta funkcja, testowalna. |
| `_tekst(el)` *(wewn.)* | — |
| `_bez_wstepu(tekst)` *(wewn.)* | Opis bez reklamy i naglowka redakcji z POCZATKU. |
| `_skrot(*elementy)` *(wewn.)* | Pierwszy niepusty opis wpisu, bez HTML-a, przyciety do `SKROT_ZNAKOW`. |
| `_data_rss(napis)` *(wewn.)* | `pubDate` RSS (RFC 2822) albo data ISO -> RRRR-MM-DD; pusto, gdy nie da sie. |
| `wpisy_z_kanalu(nazwa, tresc)` | Kanal RSS 2.0 albo Atom (blog laboratorium, lista publikacji) -> kandydaci. |
| `przeplot_zrodel(po_zrodlach)` | Po jednym wpisie z kazdego zrodla na zmiane, od najswiezszych. |
| `_rdzen(temat)` *(wewn.)* | Slowa nosne tytulu — do porownywania, czy dwa kanaly mowia o tym samym. |
| `_numer_wersji(slowo)` *(wewn.)* | Czy token wyglada na numer wydania: ma cyfre i nie jest rokiem. |
| `wielkie_wydarzenia(korpus, min_kanalow, min_wspolnych, swiezosc_dni, min_kanalow_premiery)` | Rzeczy, o ktorych mowi NARAZ kilka roznych kanalow. |
| `_cache_key()` *(wewn.)* | — |
| `korpus_kanalow(ile)` | — |

### `tekst_strony.py` — treść wskazanego artykułu zamiast menu strony — odczyt bez modelu

60 wierszy, 1 funkcji na poziomie modułu, 1 klas

| funkcja | co robi |
|---|---|
| `tekst_z_html(body)` | Prefer publisher-marked prose, including an empty/unavailable body. |

### `aktualne_modele.py` — jakie modele istnieją DZIŚ; pytane na żywo, nie z pamięci

244 wierszy, 4 funkcji na poziomie modułu, 0 klas

| funkcja | co robi |
|---|---|
| `_swieze(dane)` *(wewn.)* | Czy zapisana odpowiedz jest jeszcze wazna. |
| `wczytaj()` | Ostatnia zapisana odpowiedz NA TO SAMO PYTANIE. Pusty slownik, gdy nie ma, |
| `pobierz(conn, run_id, wymus)` | Aktualny stan modeli. Z pliku, gdy swiezy; inaczej pyta na nowo. |
| `jako_tekst(dane)` | Stan modeli w postaci, ktora wchodzi do promptu. |

### `wersje_modeli.py` — nowsza wersja modelu u dostawcy: wykrycie, próba na żywo, przełączenie

521 wierszy, 16 funkcji na poziomie modułu, 0 klas

| funkcja | co robi |
|---|---|
| `plik()` | Stan w danych INSTANCJI — kazde konto ma wlasne zamiany i wlasna historie. |
| `rozbierz(model)` | Dostawca, rodzina i wersja z nazwy modelu; None, gdy nazwa nie pasuje. |
| `nastepca(model, lista)` | (nastepca albo None, dlaczego) — tylko z tej samej rodziny i tylko z listy. |
| `modele_w_uzyciu(cfg)` | Modele tekstowe, na ktorych naprawde chodzimy: role plus modele zapasowe. |
| `lista_modeli(dostawca)` | Identyfikatory, ktore dostawca dzis podaje. None = nie wiem (brak klucza, siec). |
| `zarejestruj(cfg, stary, nowy, cena)` | Cennik i narzedzie wyszukiwania dla nastepcy, zanim cokolwiek go zawola. |
| `przestaw(cfg, stary, nowy, cena)` | Kazde miejsce, w ktorym stoi `stary`, dostaje `nowy`. Oddaje liste miejsc. |
| `wczytaj()` | — |
| `zapisz(dane)` | — |
| `_koniec_lancucha(zamiany, model)` *(wewn.)* | a -> b, a pozniej b -> c: model `a` ma trafic od razu na `c`. |
| `zastosuj(cfg)` | Naklada zapisane zamiany na zaladowana konfiguracje. Bez sieci i bez kosztu. |
| `cena_zapisana(zamiany, nowy)` | Stawka `nowy` z cennika dostawcy, zapisana przy zamianie; None, gdy jej nie ma. |
| `sprawdz_na_zywo(nowy)` | Jedno male wywolanie nastepcy przez `llm.call` — ta sama droga co produkcja. |
| `sprawdz_i_przelacz(conn, run_id)` | Raz na dobe: listy dostawcow, nastepcy, proba na zywo, zapis zamian. |
| `cofnij(model)` | Usuwa zamiane `model -> ...`. Nastepny start procesu chodzi po staremu. |
| `main(argv)` | — |

### `cennik_dostawcy.py` — stawka nowego modelu z oficjalnego cennika dostawcy, sprawdzana przy zamianie; bez niej 1:1 jak poprzednik

188 wierszy, 9 funkcji na poziomie modułu, 0 klas

| funkcja | co robi |
|---|---|
| `dostawca_modelu(model)` | Dostawca, ktorego cennik umiemy odczytac; None dla reszty. |
| `_kwota(tekst)` *(wewn.)* | — |
| `nazwa_anthropic(model)` | `claude-opus-5-5` -> „Claude Opus 5.5"; data na koncu nie zmienia nazwy. |
| `z_cennika_anthropic(md, model)` | Stawka z tabeli cen modeli w dokumentacji Anthropic; None, gdy nie ma. |
| `z_cennika_openai(strona, model)` | Stawka z pierwszego wiersza modelu na stronie cennika OpenAI. |
| `wiarygodna(cena, wzor)` | Czy liczby wygladaja na cennik: wejscie < wyjscie, cache <= wejscie, |
| `podwyzka(cena, wzor)` | O ile nastepca drozszy od poprzednika (0.25 = o 25%), po wejsciu + wyjsciu. |
| `_pobierz(url)` *(wewn.)* | — |
| `stawka_u_dostawcy(model, wzor, pobierz)` | (stawka, zrodlo) z cennika dostawcy albo (None, powod). Bez wyjatkow. |

### `artykul_z_puli.py` — artykuł bierze temat z tej samej puli, co notki

1947 wierszy, 16 funkcji na poziomie modułu, 0 klas

| funkcja | co robi |
|---|---|
| `temat_z_faktu(conn, run_id, fakt)` | Zamienia udokumentowany fakt w brief artykulu. |
| `glebokosc_z_oceny(ocena)` | RICH / SINGLE / THIN — liczone z tego, co `warto_pisac` ZOBACZYLO. |
| `_pola_glebi_puste(brief)` *(wewn.)* | Czy model zostawil WSZYSTKIE pola glebi puste — czyli nie odpowiedzial wcale. |
| `uniesie_artykul(brief)` | Czy rekord ma material na artykul przed platnym researchem. |
| `wybierz_fakt(conn, run_id, ile)` | Swiezy fakt z puli ciekawostek, ktory NIE powtarza zadnego artykulu. |
| `artykul_nalezny(teraz)` | Czy dzis ma powstac artykul — i dlaczego tak albo nie. |
| `main()` | Otwiera przebieg, oddaje robote i ZAMYKA go — takze przy wyjatku. |
| `_zrob_miejsce_na_fakt(card)` *(wewn.)* | Robi miejsce na wstrzykniete twierdzenie, nie tracac zadnego ZRODLA. |
| `_rozszerz_najstarsze(card, data_faktu)` *(wewn.)* | Data wstrzyknietego zrodla wazy — ale TYLKO w strone ostrzezenia. |
| `_przebieg(conn, run_id)` *(wewn.)* | — |
| `_katalog_ratunku()` *(wewn.)* | Katalog OBOK `ARTICLES_DIR`, nigdy w nim. |
| `_opublikuj(sciezka)` *(wewn.)* | Wystawia gotowy artykul, probujac wiecej niz raz. NIE JEST BRAMKA. |
| `_ramka(powod, brak, katalog)` *(wewn.)* | Ostrzezenie, ktore idzie na POCZATEK `.md`, a nie tylko obok niego. |
| `_zrodla(card)` *(wewn.)* | Sekcja `## Sources` — bez pytania bazy o nazwy zrodel. |
| `_ratuj_tekst(run_id, brief, card, draft, etap, exc, raport)` *(wewn.)* | Gotowy tekst na dysk, gdy budzet albo wylacznik przerywa PO pisaniu. |
| `_napisz_i_zapisz(conn, run_id, brief, card)` *(wewn.)* | Od bramki „warto pisac" do zapisu i grafiki. |

### `norma.py` — licznik produkcji: ile agent wystawil wobec normy dziennej

1181 wierszy, 13 funkcji na poziomie modułu, 0 klas

| funkcja | co robi |
|---|---|
| `budzety_dzienne()` | Ile agent SOBIE ZALOZYL kazdego dnia — z pliku, nie z dzisiejszej konfiguracji. |
| `_data(dzien)` *(wewn.)* | „2026-08-30" -> datetime w UTC. `cichy_dzien` pyta o obiekt, nie napis. |
| `_poprawna_data(dzien)` *(wewn.)* | Czy da sie z tego zrobic date. Zepsuty wpis ma znikac, nie zabijac raport. |
| `wczytaj(dni)` | (zrobione, nieudane) — liczniki per dzien i rodzaj. |
| `slad_dziennika(zalozone)` | (najstarszy znany dzien, zbior dni z JAKIMKOLWIEK wpisem w dzienniku). |
| `_znak(ile, norma)` *(wewn.)* | Jak daleko od planu NA TEN DZIEN. Sam PROCENT jest ten sam, co w `alarm.py`. |
| `dni_okna(dni, z_wpisami, zalozone, najstarszy)` | Wszystkie dni okna — TAKZE te, w ktorych nie wyszlo NIC. |
| `_komorka(ile, cel, wyciszony, ma_wpisy, w_toku, szacowany)` *(wewn.)* | Jedna kratka tabeli. `cel is None` znaczy „planu nie znamy". |
| `przebiegow_dzis()` | Ile przebiegow agenta domknelo sie dzis. Zero, gdy bazy nie ma. |
| `godziny_przebiegow()` | Minuty od polnocy UTC, o ktorych systemd odpala agenta. |
| `przebiegow_naleznych(teraz)` | (ile przebiegow POWINNO juz oddac swoja czesc, ile ich jest na dobe). |
| `slad(dni)` | Gdzie dokladnie psuja sie publikacje — wg pozycji w serii i odstepu. |
| `main()` | — |

### `audyt_tematow.py` — audyt segmentu tematow na zywych danych: jedenascie etapow, od kanalow po zwrot do puli

369 wierszy, 4 funkcji na poziomie modułu, 0 klas

| funkcja | co robi |
|---|---|
| `etap(nr, nazwa)` | — |
| `werdykt(nazwa, stan, szczegol)` | — |
| `bank()` | Indeks kandydatow, albo pusto — narzedzie audytowe NIE MOZE sie wywalac. |
| `main()` | — |

### `audyt_researchu.py` — audyt segmentu researchu na zywych danych: dyskoveria, pobieranie, martwe hosty, karta dowodowa

206 wierszy, 3 funkcji na poziomie modułu, 0 klas

| funkcja | co robi |
|---|---|
| `etap(nr, nazwa)` | — |
| `werdykt(nazwa, stan, szczegol)` | — |
| `main()` | — |

### `audyt_kosztow.py` — odczyt kosztow, odrzucen serwera i pamieci bez wywolan API ani zmian danych

158 wierszy, 4 funkcji na poziomie modułu, 0 klas

| funkcja | co robi |
|---|---|
| `_json(path, default)` *(wewn.)* | — |
| `_failure(note)` *(wewn.)* | — |
| `collect(directory, min_run)` | — |
| `main()` | — |

### `audyt_systemu.py` — audyt CALEGO systemu na zywych danych: publikowanie, normy, komentarze, statystyki, artykul, pieniadze, pamiec

723 wierszy, 8 funkcji na poziomie modułu, 0 klas

| funkcja | co robi |
|---|---|
| `czy_pominiecie(rodzaj)` | Czy ten wpis jest pominieciem. Po KONCOWCE nazwy, nie po liscie nazw. |
| `policz_rodzaje(wpisy)` | (udane, nieudane, pominiete) — trzy liczniki, bo stany naprawde sa trzy. |
| `etap(nr, nazwa)` | — |
| `werdykt(nazwa, stan, szczegol)` | — |
| `dziennik()` | — |
| `dzien(w)` | — |
| `ocen_pomiary(pomiary, wpisy)` | Czy cokolwiek UMKNELO pomiarowi. Nie to samo, co „nie ma jeszcze pomiaru". |
| `main()` | — |

### `wzajemnosc.py` — czy zaczepieni sie odwzajemniaja: liczy PO naszej akcji, osobno stan nieorzekalny

1458 wierszy, 26 funkcji na poziomie modułu, 0 klas

| funkcja | co robi |
|---|---|
| `po_zmianie_tematu(kiedy)` | Czy ten wpis jest z obecnej epoki konta. |
| `wczytaj(nazwa)` | Wiersze pliku JSONL z katalogu danych. Uszkodzona linia nie kasuje reszty. |
| `_chwila(tekst)` *(wewn.)* | ISO-8601 na moment w UTC, bez strefy. Zwraca None zamiast rzucac. |
| `_nazwa(tekst)` *(wewn.)* | Nazwa wyswietlana do porownywania: male litery, jedna spacja. |
| `_uchwyt(tekst)` *(wewn.)* | Uchwyt do porownywania: male litery, same znaki alfanumeryczne. |
| `_licznik_z_chwili(kiedy, liczniki)` *(wewn.)* | Zapis `wzrost.jsonl` z tego samego momentu, co zrzut imienny — albo nic. |
| `zrzuty_czytelnikow()` | Zrzuty po kolei, KAZDY Z OCENA, CZY NIE JEST OKROJONY. |
| `czytelnicy()` | Uchwyt czytelnika -> co o nim wiemy ze zrzutow. |
| `kolejnosc(wpis, akcja)` | Czy czytelnik pojawil sie PO naszym dzialaniu, PRZED nim, czy nie wiadomo. |
| `okno_pomiaru()` | Od kiedy do kiedy w ogole widzimy, kto nas czyta. |
| `pokrycie()` | Ilu czytelnikow LICZY Substack, a ilu umiemy nazwac po imieniu. |
| `_pusty_kubel()` *(wewn.)* | Swiezy komplet licznikow. Funkcja, a nie stala: `dict(STALA)` kopiuje |
| `zaczepienia()` | Kogo zaczepilismy — osobno udane, nieudane i POMINIETE. |
| `odwzajemnienie()` | Ilu z zaczepionych pojawilo sie POTEM na naszej liscie czytelnikow. |
| `slepe_okno()` | O ile nasze najstarsze zaczepienie wyprzedza pierwszy zrzut czytelnikow. |
| `_reakcje()` *(wewn.)* | Zdarzenia `skutek` rozdzielone na kubelki plus licznik typow nieznanych. |
| `skad_przyszli()` | Ilu naszych czytelnikow zetknelo sie wczesniej z nasza trescia. |
| `_nasze_pozycje()` *(wewn.)* | Identyfikator wystawionej tresci -> rodzaj i chwila wystawienia. |
| `kanal_reakcji(reakcja, pozycje)` | Ktorego NASZEGO kanalu dotknal czlowiek — z CELU reakcji, nie z jej typu. |
| `opoznienia()` | Dwa rozne czasy, celowo NIE zsumowane w jeden. |
| `kanaly()` | Co poprzedzilo pojawienie sie czytelnika — osobowo i pozycyjnie. |
| `pomiar_oslepl()` | Czy w ogole mamy z czego liczyc wzajemnosc. |
| `_procent(licznik, mianownik)` *(wewn.)* | — |
| `naglowek()` | Jeden wiersz bez zrzutow albo cztery do szesciu. Liczby z mianownikiem. |
| `raport()` | Pelna odpowiedz na cztery pytania. Kazda liczba z mianownikiem. |
| `main()` | — |

### `migracja_okno_promocji.py` — jednorazowo: data publikacji z dziennika do kolejki promocji

113 wierszy, 2 funkcji na poziomie modułu, 0 klas

| funkcja | co robi |
|---|---|
| `daty_publikacji()` | Tytul artykulu -> data pierwszej udanej publikacji (YYYY-MM-DD). |
| `main()` | — |
