# „W tę samą stronę” – scenariusz

Scenariusz napisał Codex (Astra). W ujęciach mogą być drobne zmiany: obowiązuje `sceny.py`.

# 4. W tę samą stronę

## Krótka krytyka

Największym zagrożeniem jest zbyt doskonała synchronizacja. Jeżeli trąba za każdym razem reaguje na wiertło, widz uzna to za zasadę działania świata. Finał może wtedy wyglądać jak awaria mechanizmu.

Dlatego wprowadzam trzy zabezpieczenia.

- **Trąba obraca się samodzielnie już na początku.** Wiertło wtedy stoi.
- **Podczas drugiej próby trąba rusza odrobinę wcześniej niż wiertło.** Ryjec tego nie zauważa. Uważny widz może zauważyć.
- **Ostatni rozruch trąby pokazujemy bez cięcia.** Wiertło pozostaje widoczne i nieruchome. Ryjec jest już odwrócony.

Drugim zagrożeniem jest brak stawki. Sam eksperyment może szybko się znudzić. Dlatego na drodze umieszczam Ślimaka. Podczas drugiej próby znajdzie się niebezpiecznie blisko wirującego pyłu.

Ryjec zaczyna jako ciekawski badacz. Kończy jako samozwańczy pogromca trąby.

Widz pozwala mu odejść w tym przekonaniu.

---

# 1. Historia

1. Ryjec obserwuje trąbę, która obraca się nad końcem drogi i zatrzymuje nadjeżdżającego Ślimaka.
2. Chce zbadać wir końcem wiertła, lecz gwałtowne poderwanie pyłu odbiera mu odwagę.
3. Dostrzega podobieństwo między spiralą własnego wiertła a spiralą trąby i postanawia przeprowadzić eksperyment.
4. Uruchamia wiertło, a nieruchoma już trąba przypadkiem zaczyna obracać się w tę samą stronę.
5. Zatrzymuje wiertło i niemal równocześnie zatrzymuje się trąba, więc Ryjec nabiera pewności.
6. Powtarza próbę, lecz tym razem wir zagraża Ślimakowi, więc Ryjec gwałtownie hamuje wiertło i znów przypadkiem trafia na zatrzymanie trąby.
7. Ślimak wycofuje się, a Ryjec sprawdza skuteczność swojego działania, prostuje się dumnie i odlatuje.
8. Za jego plecami trąba ponownie podrywa pył, podczas gdy wiertło pozostaje nieruchome.

---

# 2. Mapa sceny

## Układ świata

Zachowuję podaną drogę, położenie leja i skalę otoczenia.

- `+X` — wschód.
- `+Y` — północ.
- `+Z` — góra.
- Droga leży na `Z = 0`.
- Kierunek ku trąbie prowadzi na północny wschód.

Ryjec ma wysokość 38 m. Skala modelu wynosi `38 / 10.47 = 3.6294`.

Przyjmuję, że Ryjec może przemieszczać się w powietrzu jako całość, zgodnie z opisem modelu. Nie wykonuje chodu. Nie animuję jego słupów.

## Położenie postaci i celów

Wszystkie współrzędne w metrach.

| Symbol | Obiekt lub cel | X | Y | Z |
|---|---|---:|---:|---:|
| R0 | Ryjec, początkowy punkt `root` | 12 | 87 | 0 |
| R1 | Ryjec podczas badania | 20 | 99 | 0 |
| R2 | Ryjec podczas drugiej próby | 24 | 105 | 0 |
| R3 | Ryjec po wycofaniu | 18 | 96 | 0 |
| R4 | Ryjec podczas odlotu | 5 | 66 | 0 |
| H0 | Łeb Ryjca na początku | 16.8 | 93.7 | 19.6 |
| H1 | Łeb podczas pierwszej próby | 24.8 | 105.7 | 19.6 |
| H2 | Łeb podczas drugiej próby | 28.8 | 111.7 | 19.6 |
| H3 | Łeb przed odwróceniem | 22.8 | 102.7 | 19.6 |
| S0 | Ślimak na początku | 42 | 131 | 0 |
| S1 | Pierwsze zatrzymanie Ślimaka | 52 | 145.5 | 0 |
| S2 | Ślimak w strefie zagrożenia | 66 | 165 | 0 |
| S3 | Ślimak po wycofaniu | 35 | 120.5 | 0 |
| F | Oś trąby | 84 | 190 | 0 |
| P | Podstawa wiru i pył | 84 | 190 | 5 |
| L | Dolna część leja | 84 | 190 | 24 |
| M | Środek widocznego leja | 84 | 190 | 58 |
| G | Cel ogólnego planu | 45 | 130 | 32 |

Pozycje łba są orientacyjne. Wynikają z `HEAD`, skali i obrotu całego modelu o około 100°. Dokładne położenie końcówki wiertła trzeba odczytać z modelu w Blenderze. Podany fragment nie określa jej długości.

Nie dodaję nowych rekwizytów. Wystarczą droga, krawężniki, skarpy i istniejący pył leja.

## Widok z góry

```text
                         +Y
                          ↑

                              F (84,190)
                             ╱
                            ╱
                       S2 ●
                          ╱
                         ╱
                    S1 ●
                       ╱
                  S0 ●
                     ╱
                S3 ●
                   ╱                 K3
              R2 ●
             R1 ●
            R3 ●              K2
           R0 ●
              ╱
          R4 ●
             ╱          K1
            ╱
           ╱
          ╱
         ╱         K0

 ───────────────────────────────────────→ +X
```

## Oś akcji

Oś biegnie od Ryjca do podstawy trąby.

Wszystkie kamery pozostają po południowo-wschodniej stronie tej osi. Ujęcie subiektywne leży niemal na niej.

| Strefa kamery | Położenie | Funkcja |
|---|---|---|
| K0 | Południe, początek drogi | Skala świata i głębia |
| K1 | Za Ryjcem, po jego prawej stronie | Porównanie wiertła z lejem |
| K2 | Wschód od Ryjca | Reakcje, decyzje i obrót |
| K3 | Wschód od Ślimaka | Niebezpieczeństwo przy podstawie trąby |

W planach bocznych Ryjec zajmuje lewą stronę kadru. Trąba zajmuje prawą. Ślimak znajduje się pomiędzy nimi.

Ruch ku trąbie prowadzi w prawo i w głąb obrazu. Odwrót prowadzi w lewo i ku widzowi.

---

# 3. Ostateczna lista ujęć

**19 ujęć · 48 taktów · 120 sekund · 2880 klatek**

Zapis `12.3` oznacza takt 12, uderzenie 3.

Kamera jest zapisana jako `miejsce → cel / ogniskowa`. Współrzędne dotyczą świata. Przyjmuję sensor 36 mm i obraz 16:9.

## I. Co to jest?

| Nr | nazwa_ujecia | Takty od–do (liczba) | Co się dzieje | Kamera |
|---:|---|---|---|---|
| 01 | `koniec_drogi` | 1–3 (3) | **1.1** Ślimak jedzie w głąb drogi. Ryjec nieruchomy. Trąba już wiruje. **2.2** Ryjec kieruje łeb ku niej. **3.1** Zaczyna się zbliżać. Widać całą geografię. | `(-2,-24,14) → (41,132,35)` / **24 mm**. Powolny najazd do `(1,-12,15)`. |
| 02 | `ciekawski_ryj` | 4–5 (2) | **4.1** Nieruchome wiertło wysuwa się wraz z całym Ryjcem w stronę wiru. **5.1** Łeb pochyla się. Ryjec próbuje sięgnąć dalej. | `(49,88,23) → (22,102,21)` / **70 mm**. Delikatne prowadzenie łba. |
| 03 | `pyl_na_drodze` | 6–7 (2) | **6.1** Trąba gwałtownie przyspiesza. Pył przecina optycznie drogę. **6.3** Ślimak hamuje. **7.1** Ryjec cofa łeb. **7.4** Lej zamiera. | `(88,92,9) → (61,156,15)` / **35 mm**. Statyczna. Ślimak na pierwszym planie, lej za nim. |
| 04 | `brak_odwagi` | 8–8 (1) | **8.1** Ryjec pozostaje odchylony. **8.3** Opuszcza łeb i ustawia wiertło na tle drogi. | `(43,101,25) → (24,105,20)` / **85 mm**. Statyczna. |
| 05 | `dwie_spirale` | 9–9 (1) | **9.1** Nieruchoma spirala wiertła na pierwszym planie. Nieruchomy lej w drugim. **9.3** Obie sylwetki prawie się pokrywają. | `(21,97,23) → (84,190,25)` / **50 mm**. Niemal subiektywna. Minimalna korekta kadru. |
| 06 | `pomysl` | 10–11 (2) | **10.1** Ryjec unosi łeb. **10.3** Zdecydowanie pochyla tułów do przodu. **10.4** Zastyga w pozycji do próby. **11.3** Drobne napięcie łba przed rozruchem. | `(67,73,25) → (20,100,18)` / **35 mm**. Krótki najazd o 4 m. |

**Po 25 sekundach**, na końcu taktu 10, widz zna już problem, cel i decyzję Ryjca.

Łańcuch decyzji jest zamknięty w ujęciach 03–06.

## II. Czy to działa?

| Nr | nazwa_ujecia | Takty od–do (liczba) | Co się dzieje | Kamera |
|---:|---|---|---|---|
| 07 | `pierwszy_rozruch` | 12–14 (3) | **12.1** Cisza ruchu. **12.2** Wiertło gwałtownie rusza. **12.3** Lej zaczyna wirować. **13.1** Obie spirale pracują w podobnym rytmie. **14.2** Ryjec lekko przechyla łeb. | `(35,53,24) → (53,141,25)` / **50 mm**. Statyczna. Wiertło po lewej, dolny lej po prawej. Oba widoczne przez całe ujęcie. |
| 08 | `pierwsze_hamowanie` | 15–16 (2) | **15.1** Wiertło hamuje. **15.2** Staje. **15.3** Zatrzymuje się lej. **16.1–16.4** Ryjec czeka. Obie spirale stoją. | `(33,80,23) → (49,143,23)` / **70 mm**. Ciasny plan porównawczy. Bez ruchu. |
| 09 | `mam_cie` | 17–18 (2) | **17.1** Łeb powoli się podnosi. **17.3** Tułów prostuje się. **18.1** Ślimak ponownie rusza w stronę trąby. **18.4** Ryjec pochyla się do następnej próby. | `(104,70,30) → (37,123,17)` / **35 mm**. Powolna panorama od Ryjca ku Ślimakowi. |
| 10 | `druga_proba` | 19–21 (3) | **19.1** Ryjec zbliża się jeszcze o kilka metrów. **19.4** Łeb zastyga. **20.1** Lej sam rozpoczyna obrót. **20.2** Rusza wiertło. **21.1** Oba przyspieszają. Ryjec jest przekonany o sukcesie. | `(34,60,27) → (54,148,24)` / **50 mm**. Statyczna. Ta sama zależność przestrzenna co w 07. Teraz kolejność rozruchu jest odwrotna. |

## III. Za daleko

| Nr | nazwa_ujecia | Takty od–do (liczba) | Co się dzieje | Kamera |
|---:|---|---|---|---|
| 11 | `za_blisko` | 22–24 (3) | **22.1** Ślimak wjeżdża między jasne krawężniki prowadzące pod lej. **22.3** Wirujący pył pojawia się tuż przed nim. **23.2** Ślimak gwałtownie hamuje. **23.4** Unosi głowę. **24.2** Zaczyna się cofać. | `(83,148,5) → (69,170,7)` / **35 mm**. Nisko nad drogą. Krótki odjazd wraz ze Ślimakiem. Lej wypełnia tło. |
| 12 | `dostrzega_slimaka` | 25–26 (2) | **25.1** Ryjec opuszcza wirujący ryj ku Ślimakowi. **25.3** Gwałtownie odchyla tułów. **26.1** Rozpoczyna awaryjne hamowanie. **26.2** Wiertło staje. | `(51,112,25) → (29,111,20)` / **85 mm**. Szybka korekta w dół za łbem. |
| 13 | `wir_zamiera` | 27–29 (3) | **27.1** Lej zatrzymuje się po krótkim wybiegu. Wiertło już stoi. **27.3** Ślimak kontynuuje odwrót. **28.2** Ryjec pozostaje odchylony. **29.1** Ślimak wydostaje się z zagrożonego miejsca. | `(119,81,18) → (54,145,17)` / **35 mm**. Statyczna. Wszystkie trzy elementy w jednym kadrze. |
| 14 | `czy_na_pewno` | 30–32 (3) | **30.1** Łeb podnosi się znad Ślimaka ku podstawie leja. **31.1** Ryjec przechyla go w bok. **31.3** Zastyga. **32.2** Powoli wraca do pionu. | `(49,93,24) → (26,106,21)` / **70 mm**. Bardzo powolny najazd. |

## IV. Pogromca trąby

| Nr | nazwa_ujecia | Takty od–do (liczba) | Co się dzieje | Kamera |
|---:|---|---|---|---|
| 15 | `droga_wolna` | 33–35 (3) | **33.1** Ślimak wycofuje się w stronę Ryjca. **34.1** Opuszcza głowę. **35.1** Zatrzymuje się w bezpiecznej odległości. W głębi lej nadal stoi. | `(72,97,7) → (43,133,9)` / **35 mm**. Ślimak rośnie w kadrze. Kamera nieruchoma. |
| 16 | `nieruchoma_spirala` | 36–38 (3) | **36.1** Wyraźny obraz nieruchomego wiertła. **36.3** Ryjec powoli unosi je na tle leja. **37.2–38.4** Obie spirale stoją. Długi, spokojny obraz przygotowujący finał. | `(30,77,22) → (45,137,24)` / **70 mm**. Statyczna. Powrót do porównania z 05, teraz po eksperymencie. |
| 17 | `pogromca` | 39–41 (3) | **39.1** Ryjec prostuje cały tułów. **39.3** Dumnie podnosi łeb. **40.1** Utrzymuje monumentalną pozę. **41.1** Jeszcze raz kontrolnie spogląda na lej. **41.4** Wszystko pozostaje nieruchome. | `(66,69,4) → (20,98,20)` / **24 mm**. Niski plan heroiczny. Powolny podjazd o 5 m. |
| 18 | `sprawa_zalatwiona` | 42–44 (3) | **42.1** Ryjec odwraca łeb od trąby. **42.3** Rozpoczyna obrót całego modelu. **43.4** Jest zwrócony w stronę początku drogi. **44.1** Rozpoczyna odlot. Wiertło i lej stoją. | `(55,84,24) → (20,96,20)` / **50 mm**. Panorama za obrotem. W końcówce widać tył Ryjca od strony leja. |
| 19 | `w_te_sama_strone` | 45–48 (4) | **45.1** Ryjec oddala się. Lej stoi. **46.1** Ryjec wciąż odlatuje, bez żadnego ruchu wiertła. **46.3** Trąba sama gwałtownie rusza. **47.1** Podrywa pył. **47.3–48.4** Ryjec odlatuje dumnie. Za nim wiruje potężny lej. Koniec bez reakcji Ryjca. | `(157,20,39) → (44,126,31)` / **35 mm**. Całkowicie nieruchoma. Ryjec po lewej, lej po prawej. Żadnego cięcia po rozruchu. |

### Kontrola metrażu

| Część | Ujęcia | Takty | Czas |
|---|---|---:|---:|
| Co to jest? | 01–06 | 11 | 27,5 s |
| Czy to działa? | 07–10 | 10 | 25 s |
| Za daleko | 11–14 | 11 | 27,5 s |
| Pogromca trąby | 15–19 | 16 | 40 s |
| **Razem** | **19** | **48** | **120 s** |

Tylko ostatnie ujęcie trwa cztery takty.

---

# 4. Ścieżki ruchu

## 4.1. Konwencje animacji

- 1 uderzenie = 15 klatek.
- 1 takt = 60 klatek.
- Pierwsza klatka filmu = 1.
- Ostatnia renderowana klatka = 2880.
- `49.1` oznacza granicę końcową filmu, czyli klatkę 2881.

Przeliczenie czasu na klatkę:

```python
frame = 1 + (takt - 1) * 60 + (uderzenie - 1) * 15
```

Obroty podaję w stopniach.

Dla łba i tułowia podaję odchylenia od pozycji spoczynkowej modelu.

- Elewacja dodatnia unosi przód.
- Elewacja ujemna opuszcza przód.
- Skręt dodatni prowadzi w lewo względem postaci.
- Przechył dodatni oznacza przechylenie w lewo.

Dla wiertła i leja podaję prędkość kątową w stopniach na uderzenie. Obrót należy akumulować. Nie wolno zerować fazy przy zatrzymaniu.

Ruchy żywych postaci mają łagodne wejście i wyjście. Rozruchy mechaniczne są gwałtowne. Zatrzymania utrzymują dokładnie ostatnią wartość.

## 4.2. Ryjec — cały model `ryjec`

Pozycja punktu `root`. Obrót wokół światowej osi Z.

Model ma własny ukośny kierunek `WAY`. Obrót około 107° ustawia jego przód mniej więcej wzdłuż drogi ku trąbie. Do mapy przyjmuję uproszczone ustawienie 100°.

| Klucz | Pozycja (x, y, z) | Obrót Z | Znaczenie |
|---|---|---:|---|
| 1.1 | `(12,87,0)` | 100° | Obserwacja |
| 3.1 | `(12,87,0)` | 100° | Początek zbliżenia |
| 5.3 | `(20,99,0)` | 100° | Próba sięgnięcia |
| 6.3 | `(20,99,0)` | 100° | Zaskoczenie |
| 7.2 | `(17,94,0)` | 100° | Odruchowe cofnięcie |
| 9.4 | `(17,94,0)` | 100° | Koniec obserwacji |
| 10.4 | `(20,99,0)` | 100° | Gotowość |
| 19.1 | `(20,99,0)` | 100° | Druga próba |
| 20.1 | `(24,105,0)` | 100° | Większa pewność |
| 25.3 | `(24,105,0)` | 100° | Dostrzega zagrożenie |
| 27.3 | `(18,96,0)` | 100° | Odwrót |
| 42.3 | `(18,96,0)` | 100° | Początek obrotu |
| 43.1 | `(18,96,0)` | 35° | Obrót przez stronę kamery |
| 43.4 | `(18,96,0)` | −80° | Odwrócony od leja |
| 44.1 | `(18,96,0)` | −80° | Rozpoczyna odlot |
| 45.1 | `(16,91,0)` | −80° | Nabiera prędkości |
| 46.3 | `(12,82,0)` | −80° | Nie widzi rozruchu |
| 49.1 | `(5,66,0)` | −80° | Oddala się |

Ryjec nie podskakuje. Przesuwa się płynnie. Ostatni ruch trwa aż do końca filmu.

## 4.3. `ryjec_tulow`

Obrót względem pierwotnego ustawienia tułowia. Bez dodatkowego przesuwania części.

| Klucz | Elewacja | Przechył | Znaczenie |
|---|---:|---:|---|
| 1.1 | 0° | 0° | Spokój |
| 3.1 | 0° | 0° | Zainteresowanie |
| 5.3 | −7° | 0° | Sięganie |
| 6.3 | −7° | 0° | Zawahanie |
| 7.1 | +9° | −3° | Przestraszenie |
| 8.3 | +5° | 0° | Ostrożność |
| 9.4 | +5° | 0° | Porównanie spiral |
| 10.3 | −5° | 0° | Decyzja |
| 12.2 | −5° | 0° | Rozruch |
| 12.3 | −2° | 0° | Krótki odrzut |
| 13.2 | −5° | 0° | Stabilizacja |
| 16.4 | −5° | 0° | Oczekiwanie |
| 17.3 | +1° | 0° | Pierwsza satysfakcja |
| 18.4 | −4° | 0° | Ponowne pochylenie |
| 20.2 | −8° | 0° | Mocniejsza próba |
| 20.3 | −4° | 0° | Odrzut |
| 21.2 | −8° | 0° | Praca |
| 25.2 | −8° | 0° | Dostrzega Ślimaka |
| 25.4 | +11° | −4° | Alarm |
| 27.2 | +8° | 0° | Ostrożność |
| 30.1 | +4° | 0° | Kontrola |
| 32.2 | 0° | 0° | Uspokojenie |
| 38.4 | 0° | 0° | Pewność |
| 39.3 | +10° | 0° | Triumf |
| 41.4 | +10° | 0° | Utrzymanie pozy |
| 43.2 | +4° | −5° | Obrót |
| 44.1 | +5° | 0° | Wyprostowanie |
| 49.1 | +5° | 0° | Dumny odlot |

## 4.4. `ryjec_leb`

To najważniejsza część aktorska.

Wartości są lokalnymi odchyleniami od ustawienia neutralnego. Przy ustawianiu spojrzenia trzeba uwzględnić odziedziczony obrót tułowia.

| Klucz | Elewacja | Skręt | Przechył | Znaczenie |
|---|---:|---:|---:|---|
| 1.1 | −12° | −8° | 0° | Patrzy na drogę |
| 2.2 | 0° | 0° | 0° | Dostrzega lej |
| 4.1 | −5° | 0° | 0° | Bada |
| 5.3 | −15° | 0° | +4° | Próbuje sięgnąć |
| 6.3 | −15° | 0° | +4° | Zaskoczenie |
| 7.1 | +16° | −5° | −5° | Cofnięcie |
| 8.1 | +12° | −5° | −5° | Zastygnięcie |
| 8.3 | −15° | 0° | 0° | Opuszcza ryj |
| 9.3 | −8° | 0° | +7° | Porównuje spirale |
| 10.1 | +5° | 0° | 0° | Pomysł |
| 10.4 | −9° | 0° | 0° | Celuje |
| 11.3 | −11° | 0° | 0° | Napięcie |
| 12.2 | −11° | 0° | 0° | Rozruch |
| 12.3 | −7° | 0° | 0° | Odrzut |
| 13.2 | −10° | 0° | 0° | Obserwacja |
| 14.2 | −10° | 0° | +8° | Zdumienie |
| 15.2 | −10° | 0° | +8° | Hamowanie |
| 16.4 | −10° | 0° | +8° | Sprawdza |
| 17.2 | +8° | 0° | 0° | Satysfakcja |
| 18.4 | −8° | 0° | 0° | Wraca do próby |
| 19.4 | −12° | 0° | 0° | Celuje |
| 20.3 | −8° | 0° | 0° | Odrzut |
| 21.2 | −12° | 0° | 0° | Skupienie |
| 24.4 | −12° | 0° | 0° | Nadal bada lej |
| 25.1 | −27° | −4° | 0° | Dostrzega Ślimaka |
| 25.3 | −27° | −4° | 0° | Chwila rozpoznania |
| 26.1 | +6° | −4° | −6° | Gwałtowne cofnięcie |
| 27.3 | −25° | −4° | 0° | Sprawdza Ślimaka |
| 29.4 | −25° | −4° | 0° | Śledzi odwrót |
| 30.2 | −8° | 0° | 0° | Wraca do leja |
| 31.1 | −8° | 0° | +12° | Niedowierzanie |
| 31.3 | −8° | 0° | +12° | Bezruch |
| 32.2 | −8° | 0° | 0° | Uspokojenie |
| 35.4 | −8° | 0° | 0° | Kontrola |
| 36.3 | 0° | 0° | 0° | Unosi wiertło |
| 38.4 | 0° | 0° | 0° | Potwierdzenie |
| 39.3 | +14° | 0° | 0° | Duma |
| 40.4 | +14° | 0° | 0° | Triumf |
| 41.1 | −10° | 0° | 0° | Ostatnie spojrzenie |
| 41.4 | −10° | 0° | 0° | Ostateczna pewność |
| 42.1 | +8° | −24° | 0° | Odwraca uwagę |
| 43.1 | +6° | −15° | 0° | Prowadzi obrót |
| 43.4 | +8° | 0° | 0° | Patrzy przed siebie |
| 49.1 | +8° | 0° | 0° | Nie ogląda się |

Po `43.4` łeb nie wykonuje już żadnej reakcji.

## 4.5. `ryjec_wiertlo`

Obrót wyłącznie wokół własnej osi X.

| Klucz | Prędkość | Stan |
|---|---:|---|
| 1.1 | 0°/uderzenie | Nieruchome |
| 12.2 | 0°/uderzenie | Początek pierwszego rozruchu |
| 12.3 | +240°/uderzenie | Gwałtowny rozruch |
| 13.1 | +300°/uderzenie | Praca |
| 15.1 | +300°/uderzenie | Początek hamowania |
| 15.2 | 0°/uderzenie | Zatrzymanie |
| 20.2 | 0°/uderzenie | Początek drugiego rozruchu |
| 20.3 | +360°/uderzenie | Mocniejszy rozruch |
| 21.1 | +420°/uderzenie | Pełna prędkość |
| 26.1 | +420°/uderzenie | Hamowanie awaryjne |
| 26.2 | 0°/uderzenie | Zatrzymanie |
| 49.1 | 0°/uderzenie | Pozostaje nieruchome |

Prędkość interpolowana liniowo. Kąt wynika z całki prędkości.

Po `26.2` lokalny kąt obrotu wiertła pozostaje dokładnie taki sam. Wiertło podąża jedynie za łbem.

## 4.6. `ryjec_iskra`

Iskra pozostaje w pozycji spoczynkowej względem swojego rodzica.

| Klucz | Przesunięcie lokalne | Dodatkowy obrót | Skala |
|---|---|---|---|
| 1.1 | `(0,0,0)` | `0°` | `1` |
| 49.1 | `(0,0,0)` | `0°` | `1` |

Nie wykorzystuję iskry jako kontrolki silnika. Mogłaby zasugerować magiczne połączenie z trąbą.

## 4.7. `swiat_traba_lej`

Obrót wokół światowej osi Z przechodzącej przez `(84,190,0)`.

Prędkości są mniejsze niż prędkości wiertła. Lej jest znacznie większy.

| Klucz | Prędkość | Stan |
|---|---:|---|
| 1.1 | +12°/uderzenie | Własny, spokojny obrót |
| 5.4 | +12°/uderzenie | Nadal wiruje |
| 6.1 | +18°/uderzenie | Początek przyspieszenia |
| 6.2 | +42°/uderzenie | Pierwsze poderwanie pyłu |
| 7.1 | +30°/uderzenie | Wygasanie |
| 7.4 | 0°/uderzenie | Samoczynne zatrzymanie |
| 12.3 | 0°/uderzenie | Początek pierwszego zbiegu |
| 12.4 | +24°/uderzenie | Rozruch |
| 13.2 | +30°/uderzenie | Stabilny wir |
| 15.2 | +30°/uderzenie | Hamowanie |
| 15.3 | 0°/uderzenie | Zatrzymanie |
| 20.1 | 0°/uderzenie | Samoczynny rozruch |
| 20.2 | +18°/uderzenie | Wiertło dopiero zaczyna ruszać |
| 21.1 | +36°/uderzenie | Przyspieszenie |
| 22.3 | +48°/uderzenie | Zagrożenie |
| 25.4 | +48°/uderzenie | Najsilniejszy wir |
| 26.1 | +42°/uderzenie | Początek wygaszania |
| 26.3 | +18°/uderzenie | Wybieg |
| 27.1 | 0°/uderzenie | Zatrzymanie |
| 46.3 | 0°/uderzenie | Początek finałowego rozruchu |
| 46.4 | +32°/uderzenie | Gwałtowny start |
| 47.1 | +48°/uderzenie | Poderwanie pyłu |
| 49.1 | +48°/uderzenie | Wir trwa |

Znaki obrotu trzeba sprawdzić w kamerach 07 i 10. Osie wiertła i leja są różne. W razie potrzeby należy odwrócić znak jednej ścieżki, żeby widoczny kierunek obu spiral był zgodny.

**Ważne ograniczenie modelu.** Podany świat udostępnia wyłącznie obrót leja. Poderwanie pyłu inscenizuję przez gwałtowne wprawienie w ruch istniejącej, nieregularnej podstawy. Nie dodaję osobnej animacji cząsteczek ani przesuwania leja. Jeżeli materiał okaże się osiowo symetryczny, sam obrót może być niewystarczający.

## 4.8. Ślimak — cały pojazd

Pozycja podstawy pojazdu. Przód pozostaje skierowany ku trąbie. Ślimak wycofuje się tyłem, jak pojazd cofający przed przeszkodą.

Kierunek podaję jako azymut od `+X` do przodu pojazdu.

| Klucz | Pozycja (x, y, z) | Kierunek | Stan |
|---|---|---:|---|
| 1.1 | `(42,131,0)` | 56° | Jedzie |
| 3.1 | `(46,137,0)` | 56° | Zbliża się |
| 5.1 | `(50,142.8,0)` | 54° | Kontynuuje |
| 6.3 | `(51.5,144.8,0)` | 54° | Hamuje |
| 7.1 | `(52,145.5,0)` | 54° | Zatrzymany |
| 18.1 | `(52,145.5,0)` | 54° | Ponownie rusza |
| 20.1 | `(56,151.1,0)` | 54° | Przyspiesza |
| 22.1 | `(62,159.4,0)` | 54° | Jedzie ku trąbie |
| 23.2 | `(65.5,164.2,0)` | 54° | Hamuje |
| 23.4 | `(66,165,0)` | 54° | Najbliżej leja |
| 24.2 | `(66,165,0)` | 54° | Zaczyna się cofać |
| 26.1 | `(62,159.4,0)` | 54° | Wycofuje się |
| 27.3 | `(57,152.5,0)` | 54° | Oddala się od zagrożenia |
| 29.1 | `(52,145.5,0)` | 54° | Poza najbliższą strefą |
| 31.1 | `(48,140,0)` | 55° | Mija zakręt |
| 33.1 | `(41,129.5,0)` | 56° | Zbliża się do Ryjca |
| 35.1 | `(35,120.5,0)` | 56° | Zatrzymuje się |
| 49.1 | `(35,120.5,0)` | 56° | Pozostaje bezpieczny |

Między kluczami prowadzę pojazd po podanej łamanej `LINE`, z łagodnym przejściem przez zakręt.

## 4.9. Ślimak — głowa

| Klucz | Góra–dół | W bok | Znaczenie |
|---|---:|---:|---|
| 1.1 | 0° | 0° | Patrzy na drogę |
| 5.4 | +12° | 0° | Dostrzega wir |
| 6.3 | +35° | 0° | Zaskoczenie |
| 7.3 | +26° | 0° | Obserwacja |
| 16.1 | +12° | 0° | Sprawdza drogę |
| 18.1 | 0° | 0° | Rusza |
| 22.3 | +12° | 0° | Dostrzega pył |
| 23.4 | +40° | 0° | Alarm |
| 24.2 | +30° | +45° | Szuka drogi odwrotu |
| 25.2 | +5° | +140° | Patrzy do tyłu |
| 29.1 | +5° | +140° | Kontroluje cofanie |
| 33.1 | +5° | +105° | Zwalnia |
| 34.1 | 0° | +70° | Uspokaja się |
| 35.1 | +10° | 0° | Patrzy ku trąbie |
| 49.1 | +10° | 0° | Nieruchomy |

Jeździec pozostaje nieruchomy względem pojazdu.

## 4.10. Najważniejsza synchronizacja

To osobna tabela kontrolna do montażu.

| Zdarzenie | Wiertło | Lej | Różnica |
|---|---|---|---|
| Początek filmu | Stoi | Wiruje | Pełna niezależność |
| Pierwszy rozruch | 12.2 | 12.3 | Lej później o 15 klatek |
| Pierwsze zatrzymanie | 15.2 | 15.3 | Lej później o 15 klatek |
| Drugi rozruch | 20.2 | 20.1 | **Lej wcześniej o 15 klatek** |
| Drugie zatrzymanie | 26.2 | 27.1 | Lej później o 45 klatek |
| Ostatnia kontrola | 41.4 | Stoi | Oba nieruchome |
| Odwrócenie Ryjca | 43.4 | Stoi | Oba nieruchome |
| Finałowy rozruch | Nadal stoi | 46.3 | **Lej rusza sam** |

Od pełnego odwrócenia Ryjca do ponownego rozruchu trąby mija **6,875 sekundy**.

To wystarczająco długo, żeby odwrócenie nie wyglądało jak komenda uruchamiająca wir.

---

# 5. Trzy największe ryzyka

## Ryzyko 1. Widz uwierzy w rzeczywiste sterowanie trąbą

Największe niebezpieczeństwo całego filmu.

**Test animatiku**

Pokazać film pięciu osobom bez tytułu, muzyki i objaśnień. Zatrzymać go po ujęciu 17.

Zapytać:

- Co Ryjec uważa, że potrafi?
- Czy twoim zdaniem naprawdę to potrafi?

Następnie pokazać finał.

Po finale przynajmniej cztery osoby powinny uznać wcześniejszą synchronizację za przypadek. Powinny też rozumieć, że Ryjec nadal wierzy w swój sukces.

Jeżeli widzowie mówią o zepsutym sterowaniu, zwiększyć wyprzedzenie drugiego rozruchu leja z 15 do 24 klatek. Zachować długość ujęcia.

## Ryzyko 2. Wir i niebezpieczeństwo będą niewidoczne

Ciemny lej może wyglądać identycznie podczas obrotu i postoju. Ślimak może wydawać się zbyt daleko od zagrożenia.

**Test animatiku**

Wyrenderować najpierw ujęcia 03, 07, 11 i 19. Użyć docelowego materiału pyłu. Obejrzeć w rozdzielczości 480p.

Sprawdzić trzy rzeczy.

- Czy bez wiertła w kadrze wiadomo, kiedy lej rusza?
- Czy podstawa wiru wyraźnie przesuwa swoje nieregularności względem drogi?
- Czy wiadomo, dlaczego Ślimak hamuje i się wycofuje?

Jeżeli ruch jest niewidoczny, poprawić kontrast istniejących nieregularności materiału. Jeżeli Ślimak wydaje się bezpieczny, skorygować jego najbliższą pozycję według rzeczywistego promienia podstawy leja.

## Ryzyko 3. Ryjec będzie wyglądał na biernego obserwatora

Bez mimiki pauza łatwo staje się pustym czasem. Szczególnie podczas kontroli i triumfu.

**Test animatiku**

Obejrzeć ujęcia 04–06 oraz 14–18 na uproszczonych, jednobarwnych modelach.

Widz powinien rozpoznać kolejno:

> Strach → pomysł → próba → pewność → alarm → kontrola → duma.

Jeżeli pomysł jest nieczytelny, poprawić pokrycie spiral w ujęciu 05. Jeżeli triumf jest słaby, zwiększyć różnicę między ostrożnym pochyleniem a wyprostowaną sylwetką. Zachować czas ostatniej kontroli.

---

**Najważniejsza decyzja reżyserska**

Ostatnie ujęcie należy do widza.

Ryjec już zakończył swoją historię. Jest zadowolony. Nie zatrzymuje się, nie drga i nie ogląda za siebie.

Trąba spokojnie odbiera mu zwycięstwo.

On nigdy się o tym nie dowie.
