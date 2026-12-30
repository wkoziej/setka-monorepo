# „Zgubiona gwiazda” – scenariusz

Scenariusz napisał Codex (Astra). W ujęciach mogą być drobne zmiany: obowiązuje `sceny.py`.

**Zmiana po ślepej recenzji:** ognik nie unosi się sam. Wisi na nici jak lampa, spada z niej i chce na nią wrócić. Na końcu sam puszcza nić, bo woli skakać.

## Krótka krytyka

Największy problem to podobieństwo ratunku i zabawy. Widz może uznać, że ognik po prostu znowu wypadł.

Dlatego pierwszy spadek zaczyna się bezwładnie. Przed drugim ognik zatrzymuje się, cofa i sam wyskakuje. Bębniak zdąży się przygotować.

Drugi problem to powtarzalność odbić. Każde dostaje inną funkcję. Pierwsze zaskakuje. Drugie grozi utratą ognika. Trzecie pozwala Bębniakowi zrozumieć mechanizm. Czwarte jest świadome.

Trzeci problem to skala. Bębniak ma 30 m wysokości, ale jego tafla znajduje się znacznie niżej. Wykorzystuję tę różnicę. Ognik wraca między istniejące lampy, pod konar.

**Ostatni kadr zostaje przy tafli.** Widz ma zobaczyć, że Bębniak tym razem spodziewał się gościa.

# 1. Historia

1. Ognik wypada z miejsca między dwiema lampami i zaczyna spadać ku ziemi.
2. Bębniak zauważa spadek, ocenia jego kierunek i podstawia taflę.
3. Pod ciężarem ognika ugina nogi, a ich odruchowy wyprost wyrzuca maleństwo w górę.
4. Kolejne odbicie niesie ognik niebezpiecznie blisko krawędzi bębna.
5. Bębniak ratuje go przechyłem i odkrywa, że może sterować odbiciem.
6. Odnajduje puste miejsce między lampami, głęboko przysiada i celowo wyrzuca tam ognik.
7. Ognik osiada na swoim miejscu, a Bębniak powoli się rozluźnia.
8. Ognik bierze rozbieg w powietrzu i skacze ponownie, prosto na przygotowaną taflę.

# 2. Mapa sceny

## Układ świata

- `+X` — prawa strona gaju w kamerze domyślnej.
- `+Y` — w głąb gaju.
- `+Z` — góra.
- `Z = 0` — poziom drogi.
- Wszystkie współrzędne w metrach.
- W tabelach stosuję kropkę dziesiętną.

### Skala Bębniaka

Przyjmuję skalę jednorodną `30 / 12.98 = 2.31125`.

| Parametr | Wartość |
|---|---:|
| Wysokość całkowita | 30.00 m |
| Szerokość całkowita | 34.02 m |
| Głębokość całkowita | 26.67 m |
| Promień tafli | 6.36 m |
| Tafla w spoczynku | 13.29 m |
| Dolna krawędź bębna | 9.24 m |
| Maksymalny przysiad | 4.62 m |
| Maksymalne uniesienie nogi | 1.85 m |

Wysokość całkowita obejmuje nici.

## Postacie i cele

| Element | XYZ | Funkcja |
|---|---|---|
| Bębniak na początku | `(0,5,0)` | Odpoczywa przed gajem |
| Bębniak po podejściu | `(0,8,0)` | Pozycja wszystkich odbić |
| Środek tafli T | `(0,8,13.29)` | Podstawowy punkt kontaktu |
| Dom ognika H | `(0,21,18.29)` | Puste miejsce między lampami |
| Pierwszy kontakt A | `(0,7,13.29)` | Ratunek |
| Drugi kontakt B | `(0,10,13.29)` | Niekontrolowane odbicie |
| Trzeci kontakt C | `(0,13.4,13.29)` | Zagrożenie przy brzegu |
| Czwarty kontakt D | `(0,8,13.29)` | Początek świadomego wybicia |
| Ostatni kontakt E | `(0,8,13.29)` | Początek zabawy |
| Niebezpieczna krawędź | `(0,14.36,13.29)` | Granica tafli |
| Ziemia pod ognikiem | `(0,13.4,0)` | Widoczna konsekwencja upadku |

Współrzędne kontaktów dotyczą dolnego punktu ognika. Jego rzeczywisty środek trzeba przesunąć o promień widocznego rdzenia.

## Istniejące lampy

Zachowuję ich położenie.

| Lampa | XYZ | Rola w kadrze |
|---|---|---|
| L0, bursztynowa | `(-9,21,8.5)` | Lewa granica domu |
| L1, zielona | `(8,21,20.5)` | Prawa granica domu |
| L2, zielona | `(-16,32,13.5)` | Głębia |
| L3, różowa | `(-1,38,18)` | Tło |
| L4, bursztynowa | `(15.5,27,14.5)` | Głębia |
| L5, bursztynowa | `(22,31,14)` | Głębia |

Dom ognika jest punktem w powietrzu. Nie dodaję uchwytu ani nowej lampy.

Ślimak nie występuje. W tej historii wystarczą dwaj bohaterowie.

## Widok z góry

```text
                         +Y
                          ↑

  38                     L3

  32       L2                              L5
  27                                 L4

  21             L0       H       L1
                          │
                          │
  14                  ┌───C───┐
                      │       │
  10                  │   B   │
   8                  │  T/D  │
   7                  │   A   │
   5                  └───────┘
                          │
                          │
   0 ─────────────────────┼──────────────→ +X

                                    KAMERY
                                    +X, −Y
```

### Oś akcji

Oś biegnie od środka tafli do domu ognika. Leży w płaszczyźnie `X = 0`.

Wszystkie kamery pozostają po stronie `X > 0`.

W głównych planach:

- Bębniak znajduje się niżej i po lewej.
- Dom ognika znajduje się wyżej i po prawej.
- Lot powrotny prowadzi w głąb kadru.
- Ostatni skok prowadzi ku widzowi.

Kamera domyślna służy wyłącznie jako odniesienie.

# 3. Ostateczna lista ujęć

**21 ujęć · 48 taktów · 120 sekund · 2880 klatek**

- 96 BPM.
- Jeden takt trwa 60 klatek.
- Jedno uderzenie trwa 15 klatek.
- Zapis `7.3` oznacza takt 7, uderzenie 3.
- Zakresy taktów są domknięte.
- `P` oznacza pozycję kamery.
- `C` oznacza cel kamery.
- Ogniskowe podaję dla matrycy o szerokości 36 mm. Zakładam obraz 16:9.

## Akt I — Coś spada

| Nr | nazwa_ujecia | Takty od–do (liczba) | Co się dzieje | Kamera |
|---:|---|---|---|---|
| 01 | `miejsce_ognika` | 1–2 (2) | **1.1** Ognik wisi między lampami. **1.3** Lekko opada. **2.1** Sam wraca na miejsce. **2.4** Zastyga. | `P(14,-7,19)` → `C(0,21,17)`. **50 mm**. Statyczna. |
| 02 | `caly_gaj` | 3–4 (2) | **3.1** Widać konar, lampy, ognik, Bębniaka i ziemię. **3.3** Ognik osuwa się ku przodowi. **4.1** Bębniak przerywa kołysanie. **4.3** Przechyla się ku światłu. | `P(38,-39,18)` → `C(0,15,15)`. **24 mm**. Pełny plan geografii. Bez ruchu. |
| 03 | `utrata_rownowagi` | 5–5 (1) | **5.1** Ognik mija linię lamp. **5.3** Próbuje się zatrzymać. **5.4** Zaczyna opadać. | `P(10,4,19)` → `C(0,18,18)`. **85 mm**. Krótka panorama za ognikiem. |
| 04 | `decyzja_bebniaka` | 6–7 (2) | **6.1** Bębniak zatrzymuje przechył. **6.2** Prostuje się. **6.3** Rusza pod ognik. **7.3** Przyspiesza ostatni krok. | `P(27,-19,10)` → `C(0,6,10)`. **35 mm**. Jazda 3 m w `+Y`. |
| 05 | `podstawiona_tafla` | 8–9 (2) | **8.1** Tafla wsuwa się pod tor spadania. **8.4** Nogi hamują. **9.2** Ognik przyspiesza. **9.4** Zostaje ostatnia szczelina. | `P(10,-6,16)` → `C(0,7,14)`. **70 mm**. Pochylenie w dół za ognikiem. |

**Po 22,5 s widz zna problem, cel i decyzję Bębniaka.**

## Akt II — Nie daje się zatrzymać

| Nr | nazwa_ujecia | Takty od–do (liczba) | Co się dzieje | Kamera |
|---:|---|---|---|---|
| 06 | `pierwszy_ratunek` | 10–11 (2) | **10.1** Kontakt A. **10.2** Tafla ustępuje. **10.4** Nogi się uginają. **11.2** Bębniak nieruchomieje z ognikiem. **11.4** Zaczyna się odruchowy wyprost. | `P(23,-15,7)` → `C(0,8,9)`. **35 mm**. Niski plan nóg i bębna. Statyczna. |
| 07 | `ucieka_w_gore` | 12–13 (2) | **12.1** Ognik odrywa się od tafli. **12.3** Bębniak zatrzymuje wyprost. **13.2** Ognik wciąż się wznosi. | `P(12,-5,14)` → `C(0,8,14)`. **85 mm**. Panorama pionowa do `C(0,8.5,17.29)`. |
| 08 | `pierwszy_wierzcholek` | 14–15 (2) | **14.1** Pierwszy szczyt. **14.3** Ognik zaczyna wracać. **15.1** Bębniak odchyla się pod jego tor. **15.4** Próbuje znieruchomieć. | `P(34,-17,20)` → `C(0,10,12)`. **35 mm**. Lekki najazd o 2 m. |
| 09 | `za_mocno` | 16–18 (3) | **16.1** Kontakt B. **16.3** Bębniak ugina się głębiej. **17.2** Próbuje utrzymać przysiad. **17.4** Nogi puszczają. **18.1** Drugie wybicie. **18.4** Ognik oddala się od środka. | `P(18,-7,11)` → `C(0,9,11.5)`. **50 mm**. Zjazd o 2 m i powrót z korpusem. |
| 10 | `wyzej_i_dalej` | 19–20 (2) | **19.1** Ognik przekracza wysokość pierwszego szczytu. **20.3** Osiąga drugi. Pod nim zostaje coraz mniej tafli. | `P(14,0,20)` → `C(0,11.7,19)`. **70 mm**. Delikatna panorama w `+Y`. |
| 11 | `za_krawedzia` | 21–22 (2) | **21.1** Widać brzeg bębna i ziemię pod nim. **21.3** Ognik spada ku obręczy. **22.2** Bębniak zaczyna przechylać korpus. **22.4** Ognik niemal mija taflę. | `P(13,5,27)` → `C(0,14,9)`. **24 mm**. Strome spojrzenie w dół. Statyczna. |
| 12 | `ostatni_metr` | 23–24 (2) | **23.1** Kontakt C. Do brzegu zostaje 96 cm. **23.2** Dalszy brzeg idzie w górę. **23.4** Ognik przestaje oddalać się od środka. **24.3** Bębniak ugina nogi. | `P(9,8,15)` → `C(0,13.4,13)`. **85 mm**. Minimalna korekta celu w dół. |
| 13 | `odkrycie` | 25–27 (3) | **25.1** Trzecie wybicie. Ognik wraca nad środek. **26.1** Bębniak zatrzymuje przechył. **26.3** Krótko ugina i prostuje nogi bez kontaktu. **27.3** Śledzi lot całym korpusem. | `P(32,-19,12)` → `C(0,10,13)`. **35 mm**. Powolne uniesienie celu do `Z=16`. |
| 14 | `puste_miejsce` | 28–30 (3) | **28.1** Najwyższy dotąd szczyt. **28.3** Bębniak kieruje taflę ku lampom. **29.1** Kamera odsłania pusty dom. **29.3** Pauza. **30.2** Korpus wraca pod ognik. **30.4** Nogi przygotowują przysiad. | `P(22,-12,17)` → `C(0,10.7,22.29)`. **50 mm**. Panorama do `C(0,21,18.29)`, potem w dół do `C(0,8,14)`. |

## Akt III — Teraz świadomie

| Nr | nazwa_ujecia | Takty od–do (liczba) | Co się dzieje | Kamera |
|---:|---|---|---|---|
| 15 | `gleboki_przysiad` | 31–33 (3) | **31.1** Kontakt D. **31.3** Wszystkie podporowe kolana się składają. **32.2** Najniższy przysiad. **32.2–33.1** Bębniak wytrzymuje bez odbicia. **33.2** Ustawia kierunek. **33.3** Rozpoczyna kontrolowany wyprost. | `P(18,-13,4)` → `C(0,8,8)`. **35 mm**. Nisko między nogami. Kamera nieruchoma. |
| 16 | `celne_wybicie` | 34–36 (3) | **34.1** Ognik odrywa się. **34.2** Tafla kończy drganie. **35.1** Ognik leci w głąb gaju. **36.2** Mija wysokość domu. **36.4** Bębniak zamiera. | `P(8,-9,12)` → `C(0,8,13.29)`. **70 mm**. Płynne prowadzenie za ognikiem do `C(0,15.8,22.29)`. |
| 17 | `powrot_miedzy_lampy` | 37–38 (2) | **37.1** Szczyt lotu. **37.3** Ognik zaczyna opadać między lampy. **38.3** Wchodzi dokładnie w dawną lukę. **38.4** Hamuje. | `P(28,-22,19)` → `C(0,19,17)`. **35 mm**. Statyczna. W dole pozostaje fragment Bębniaka. |
| 18 | `na_swoim_miejscu` | 39–41 (3) | **39.1** Ognik osiada w H. **39.3** Małe wahnięcie. **40.1** Wraca do położenia z początku filmu. **40.3** Bębniak rozluźnia nogi. **41.1–41.4** Pełny spokój. | `P(14,-7,19)` → `C(0,21,17)`. **50 mm**. Dokładne powtórzenie ujęcia 01. Bez ruchu. |

## Epilog — Jeszcze raz

| Nr | nazwa_ujecia | Takty od–do (liczba) | Co się dzieje | Kamera |
|---:|---|---|---|---|
| 19 | `wlasny_wybor` | 42–43 (2) | **42.1** Ognik cofa się w głąb gaju. **42.3** Zatrzymuje się. **42.4** Sam rusza ku tafli. **43.1** Najpierw skacze w górę. **43.3** Dopiero teraz zaczyna spadać. | `P(8,7,19)` → `C(0,21,18.5)`. **100 mm**. Statyczna do `42.4`. Potem krótka panorama. |
| 20 | `juz_czekam` | 44–45 (2) | **44.1** Ognik zbliża się do widza. **44.2** Bębniak dostrzega skok. **44.3** Ustawia poziomo taflę. **45.1** Zaczyna przysiad przed kontaktem. **45.4** Ognik trafia nad sam środek. | `P(27,-22,17)` → `C(0,12,13)`. **35 mm**. Statyczna. Obaj bohaterowie w jednym planie. |
| 21 | `jeszcze_raz` | 46–48 (3) | **46.1** Ognik dotyka przygotowanej tafli. **46.3** Bębniak miękko ustępuje. **47.1** Krótka wspólna pauza. **47.3** Małe, celowe odbicie. **48.2** Ognik zawisa tuż nad taflą. **48.4** Zaczyna wracać. Cięcie. | `P(11,-5,15)` → `C(0,8,12.9)`. **85 mm**. Blisko mokrej tafli. Kamera zupełnie nieruchoma. |

### Kontrola długości

| Sekwencja | Ujęcia | Takty | Czas |
|---|---|---:|---:|
| Coś spada | 01–05 | 9 | 22,5 s |
| Nie daje się zatrzymać | 06–14 | 21 | 52,5 s |
| Świadomy ratunek | 15–18 | 11 | 27,5 s |
| Zabawa | 19–21 | 7 | 17,5 s |
| **Razem** | **21** | **48** | **120 s** |

Żadne ujęcie nie przekracza trzech taktów.

# 4. Ścieżki ruchu

## 4.1. Zasady animacji

Numer klatki w Blenderze:

```python
frame = 1 + (takt - 1) * 60 + (uderzenie - 1) * 15
```

Render obejmuje klatki `1–2880`.

Przyjmuję baśniową grawitację ognika. Jest lekki i unosi się w powietrzu. Ziemska grawitacja skróciłaby odbicia do kilku sekund.

Podczas swobodnego lotu stosuję parabole. Bez dodatkowego zatrzymania na szczycie.

Podczas kontaktu ognik dziedziczy położenie powierzchni tafli. Nie przenika przez nią.

## 4.2. Ognik — `swiat_gaj_ognik`

Wartości oznaczają światowe XYZ dolnego punktu ognika.

`T(x,y)` oznacza rzeczywistą wysokość poruszającej się tafli w danym punkcie. Uwzględnia przysiad, przechył i ruch membrany.

| Takt.uderzenie | XYZ | Ruch |
|---|---|---|
| 1.1 | `(0,21,18.29)` | Spoczynek |
| 1.3 | `(0,21,17.99)` | Małe opadnięcie |
| 2.1 | `(0,21,18.29)` | Powrót |
| 2.4 | `(0,21,18.29)` | Bezruch |
| 3.3 | `(0,20.5,18.24)` | Początek osuwania |
| 4.3 | `(0,19.5,18.15)` | Dryf |
| 5.1 | `(0,18.5,18.05)` | Utrata miejsca |
| 5.3 | `(0,17.5,18.08)` | Słaba próba zatrzymania |
| 6.1 | `(0,16,18.00)` | Początek swobodnego spadku |
| 8.1 | `(0,11.5,16.82)` | Przyspieszenie |
| 9.1 | `(0,9.25,15.35)` | Tuż nad taflą |
| 10.1 | `(0,7,13.29)` | Kontakt A |
| 10.2–11.4 | `(0,7,T)` | Razem z taflą |
| 12.1 | `(0,7,13.29)` | Wybicie 1 |
| 14.1 | `(0,8.5,17.29)` | Szczyt 1 |
| 16.1 | `(0,10,13.29)` | Kontakt B |
| 16.2–17.4 | `(0,10,T)` | Razem z taflą |
| 18.1 | `(0,10,13.29)` | Wybicie 2 |
| 20.3 | `(0,11.7,19.54)` | Szczyt 2 |
| 23.1 | `(0,13.4,13.29)` | Kontakt C |
| 23.2 | `(0,13.4,T)` | Zatrzymanie przy brzegu |
| 24.3 | `(0,12.8,T)` | Powrót do wnętrza tafli |
| 25.1 | `(0,12.8,13.29)` | Wybicie 3 |
| 28.1 | `(0,10.4,22.29)` | Szczyt 3 |
| 31.1 | `(0,8,13.29)` | Kontakt D |
| 31.2–33.4 | `(0,8,T)` | Kontrolowany przysiad |
| 34.1 | `(0,8,13.29)` | Wybicie 4 |
| 35.1 | `(0,10.6,18.29)` | Lot ku lampom |
| 36.1 | `(0,13.2,21.29)` | Ponad domem |
| 37.1 | `(0,15.8,22.29)` | Szczyt 4 |
| 38.1 | `(0,18.4,21.29)` | Opadanie |
| 38.3 | `(0,19.9,19.95)` | Początek hamowania |
| 39.1 | `(0,21,18.29)` | Powrót do domu |
| 39.3 | `(0,21.15,18.09)` | Resztkowe wahnięcie |
| 40.1 | `(0,21,18.29)` | Wyrównanie |
| 41.4 | `(0,21,18.29)` | Koniec triumfu |
| 42.1 | `(0,21.3,18.24)` | Początek cofnięcia |
| 42.3 | `(0,22.4,18.05)` | Koniec rozbiegu |
| 42.4 | `(0,22.4,18.05)` | Świadoma pauza |
| 43.1 | `(0,20.5,19.29)` | Dobrowolny skok |
| 43.3 | `(0,18.4,19.12)` | Początek opadania |
| 44.1 | `(0,16.3,18.55)` | Lot ku widzowi |
| 45.1 | `(0,12.2,16.32)` | Nad Bębniakiem |
| 46.1 | `(0,8,12.59)` | Kontakt z przygotowaną taflą |
| 46.2–47.2 | `(0,8,T)` | Miękkie przyjęcie |
| 47.3 | `(0,8,12.89)` | Małe wybicie |
| 48.2 | `(0,8,13.79)` | Ostatni szczyt |
| 48.4 | `(0,8,13.39)` | Powrót ku tafli |
| koniec | `(0,8,12.89)` | Następny kontakt na granicy cięcia |

### Parametry głównych odbić

| Lot | Czas do szczytu | Wysokość nad taflą | Zmiana Y |
|---|---:|---:|---:|
| 1 | 5 s | 4.00 m | +3.0 m |
| 2 | 6,25 s | 6.25 m | +3.4 m |
| 3 | 7,5 s | 9.00 m | −4.8 m |
| 4 | 7,5 s | 9.00 m | +13.0 m do domu |

Dla pierwszych trzech odbić można użyć tej samej grawitacji `0.32 m/s²`.

```python
z = z_start + v_start * t - 0.16 * t**2
```

Prędkości początkowe wynoszą kolejno `1.6`, `2.0` i `2.4 m/s`.

Czwarte wybicie zachowuje wysokość trzeciego. Nową umiejętnością Bębniaka jest celność.

## 4.3. Bębniak — ruch całego modelu

`ΔZ` oznacza obniżenie korpusu względem pozycji spoczynkowej.

`RX` oznacza przechył wokół osi X, liczony wokół środka tafli.

Dodatni `RX` podnosi brzeg od strony lamp. Ujemny kieruje normalną tafli ku lampom.

Wartości dotyczą całego zespołu bębna. Nogi kompensują jego ruch.

| Takt.uderzenie | X | Y | ΔZ | RX | Znaczenie |
|---|---:|---:|---:|---:|---|
| 1.1 | 0 | 5 | 0 | 0° | Spoczynek |
| 2.1 | 0 | 5 | −0.15 | 0.5° | Kołysanie |
| 3.1 | 0 | 5 | 0 | 0° | Powrót |
| 4.1 | 0 | 5 | 0 | 0° | Zatrzymanie |
| 4.3 | 0 | 5 | −0.20 | −3° | Spojrzenie ku ognikowi |
| 5.4 | 0 | 5 | −0.20 | −3° | Obserwacja |
| 6.2 | 0 | 5 | 0 | 0° | Decyzja |
| 6.3 | 0 | 5.2 | −0.15 | −1° | Ruszenie |
| 7.3 | 0 | 6.8 | −0.25 | −1.5° | Przyspieszenie |
| 8.1 | 0 | 7.6 | −0.10 | 0° | Podstawienie |
| 8.4 | 0 | 8 | −0.30 | 1° | Hamowanie |
| 9.3 | 0 | 8 | 0 | 0° | Gotowość |
| 10.1 | 0 | 8 | 0 | 0° | Kontakt A |
| 10.4 | 0 | 8 | −1.20 | 0° | Pierwsze ugięcie |
| 11.2 | 0 | 8 | −1.20 | 0° | Próba zatrzymania |
| 11.4 | 0 | 8 | −0.75 | 0° | Odruch |
| 12.1 | 0 | 8 | 0 | 0° | Wybicie 1 |
| 12.3 | 0 | 8 | −0.15 | 0° | Zaskoczenie |
| 14.1 | 0 | 8 | −0.15 | −2° | Śledzenie |
| 15.1 | 0 | 8 | −0.20 | −3° | Korekta |
| 15.4 | 0 | 8 | 0 | 0° | Napięcie |
| 16.1 | 0 | 8 | 0 | 0° | Kontakt B |
| 16.3 | 0 | 8 | −2.10 | 0° | Głębsze ugięcie |
| 17.2 | 0 | 8 | −2.10 | 0° | Powstrzymywanie |
| 17.4 | 0 | 8 | −0.95 | 0° | Nogi puszczają |
| 18.1 | 0 | 8 | 0 | 0° | Wybicie 2 |
| 20.3 | 0 | 8 | −0.20 | −3° | Ognik odchodzi |
| 22.2 | 0 | 8 | −0.15 | −1° | Rozpoznanie zagrożenia |
| 23.1 | 0 | 8 | 0 | 0° | Kontakt C |
| 23.2 | 0 | 8 | −0.65 | 6° | Ratowanie przy brzegu |
| 23.4 | 0 | 8 | −1.60 | 7° | Zatrzymanie ucieczki |
| 24.3 | 0 | 8 | −2.80 | 5° | Ugięcie |
| 24.4 | 0 | 8 | −1.50 | 4° | Wyprost |
| 25.1 | 0 | 8 | 0 | 0° | Wybicie 3 |
| 26.1 | 0 | 8 | 0 | 0° | Bezruch |
| 26.3 | 0 | 8 | −0.55 | 0° | Próba mechanizmu |
| 27.1 | 0 | 8 | 0 | 0° | Próbny wyprost |
| 27.3 | 0 | 8 | −0.15 | −1° | Obserwacja |
| 28.3 | 0 | 8 | −0.35 | −5° | Spojrzenie ku lampom |
| 29.4 | 0 | 8 | −0.35 | −5° | Zrozumienie |
| 30.2 | 0 | 8 | 0 | 0° | Powrót pod ognik |
| 31.1 | 0 | 8 | 0 | 0° | Kontakt D |
| 31.3 | 0 | 8 | −2.30 | 0° | Kontrolowane ugięcie |
| 32.2 | 0 | 8 | −4.10 | 0° | Najgłębszy przysiad |
| 33.1 | 0 | 8 | −4.10 | 0° | Utrzymanie |
| 33.2 | 0 | 8 | −3.75 | −4° | Celowanie |
| 33.3 | 0 | 8 | −2.90 | −5° | Wyprost |
| 33.4 | 0 | 8 | −1.60 | −5° | Przyspieszenie |
| 34.1 | 0 | 8 | 0 | −5° | Wybicie 4 |
| 34.3 | 0 | 8 | −0.25 | −3° | Wygaszenie |
| 36.4 | 0 | 8 | −0.25 | −3° | Oczekiwanie |
| 39.1 | 0 | 8 | −0.25 | −3° | Obserwacja domu |
| 40.3 | 0 | 8 | −0.65 | 0° | Ulga |
| 41.1 | 0 | 8 | 0 | 0° | Spokój |
| 44.2 | 0 | 8 | −0.20 | −3° | Rozpoznanie skoku |
| 44.3 | 0 | 8 | 0 | 0° | Ustawienie |
| 45.1 | 0 | 8 | −0.25 | 0° | Przygotowanie |
| 46.1 | 0 | 8 | −0.70 | 0° | Oczekiwany kontakt |
| 46.3 | 0 | 8 | −1.55 | 0° | Miękkie przyjęcie |
| 47.1 | 0 | 8 | −1.55 | 0° | Wspólna pauza |
| 47.3 | 0 | 8 | −0.40 | 0° | Zaproszenie do zabawy |
| 48.4 | 0 | 8 | −0.40 | 0° | Oczekiwanie |

Pozostałe obroty korpusu wynoszą `0°`.

Najgłębsze obniżenie wynosi 4,10 m. Pozostaje 52 cm zapasu względem podanego maksimum.

## 4.4. Nogi — wszystkie osiem kompletów

Sterowanie przez istniejące `bebniak_biodro_i` i `bebniak_kolano_i`.

Zgodnie z opisem modelu nie obracam osobno `bebniak_noga_i`.

| Indeks | Części sterowane | Funkcja | Grupa |
|---:|---|---|---|
| 0 | `bebniak_biodro_0`, `bebniak_kolano_0` | Uniesiona | C |
| 1 | `bebniak_biodro_1`, `bebniak_kolano_1` | Podporowa | A |
| 2 | `bebniak_biodro_2`, `bebniak_kolano_2` | Podporowa | B |
| 3 | `bebniak_biodro_3`, `bebniak_kolano_3` | Podporowa | A |
| 4 | `bebniak_biodro_4`, `bebniak_kolano_4` | Podporowa | B |
| 5 | `bebniak_biodro_5`, `bebniak_kolano_5` | Podporowa | A |
| 6 | `bebniak_biodro_6`, `bebniak_kolano_6` | Uniesiona | C |
| 7 | `bebniak_biodro_7`, `bebniak_kolano_7` | Uniesiona | C |

### Podejście

Klucze podają przesunięcie końca nogi względem początkowego położenia w świecie.

Zapis `(ΔY, ΔZ)` w metrach.

| Takt.uderzenie | Grupa A | Grupa B |
|---|---|---|
| 6.2 | `(0,0)` | `(0,0)` |
| 6.3 | `(0.3,0.65)` | `(0,0)` |
| 6.4 | `(0.9,1.10)` | `(0,0)` |
| 7.1 | `(1.5,0)` | `(0,0)` |
| 7.2 | `(1.5,0)` | `(0.8,1.20)` |
| 7.3 | `(1.5,0)` | `(1.8,0)` |
| 7.4 | `(2.3,1.00)` | `(1.8,0)` |
| 8.1 | `(3,0)` | `(1.8,0)` |
| 8.2 | `(3,0)` | `(2.4,0.85)` |
| 8.3 | `(3,0)` | `(3,0)` |
| 8.4 | `(3,0)` | `(3,0)` |

Po `8.4` końce nóg podporowych pozostają zakotwiczone.

Przysiady wynikają z ruchu korpusu. Biodra i kolana rozwiązują położenie nóg przez IK. Zachowuję długości kości z `bones(i)`.

### Nogi uniesione — 0, 6, 7

Dodatkowe uniesienie względem ich naturalnej pozycji.

| Takt.uderzenie | Noga 0 | Noga 6 | Noga 7 |
|---|---:|---:|---:|
| 1.1 | 0 | 0 | 0 |
| 4.3 | 0.10 | 0.30 | 0.30 |
| 6.3 | 0.40 | 0.65 | 0.50 |
| 7.3 | 0.70 | 0.25 | 0.45 |
| 8.4 | 0 | 0 | 0 |
| 10.4 | 0.35 | 0.45 | 0.45 |
| 12.1 | 0 | 0 | 0 |
| 16.3 | 0.55 | 0.70 | 0.70 |
| 18.1 | 0 | 0 | 0 |
| 23.2 | 0.35 | 1.10 | 1.10 |
| 25.1 | 0 | 0 | 0 |
| 32.2 | 1.20 | 1.35 | 1.35 |
| 34.1 | 0 | 0 | 0 |
| 40.3 | 0.15 | 0.15 | 0.15 |
| 41.1 | 0 | 0 | 0 |
| 46.3 | 0.45 | 0.55 | 0.55 |
| 47.3 | 0 | 0 | 0 |

Żadna z tych nóg nie dostaje kontaktu z podłożem.

Dokładne kąty bioder i kolan wynikają z rozwiązania IK. Podane fragmenty modelu nie określają wszystkich transformacji przegubów.

## 4.5. Tafla — `bebniak_tafla`

Ruch lokalny względem korpusu.

Nie skaluję powierzchni. Porusza się cała dostępna część.

| Takt.uderzenie | Lokalne ΔZ | Znaczenie |
|---|---:|---|
| 1.1 | 0 | Spoczynek |
| 10.1 | 0 | Kontakt |
| 10.2 | −0.16 | Ustąpienie |
| 10.4 | 0 | Wyrównanie |
| 11.4 | −0.08 | Napięcie |
| 12.1 | 0 | Wybicie |
| 12.2 | +0.06 | Drganie |
| 12.3 | 0 | Zatrzymanie |
| 16.1 | 0 | Kontakt |
| 16.2 | −0.22 | Ustąpienie |
| 16.4 | 0 | Wyrównanie |
| 17.4 | −0.12 | Napięcie |
| 18.1 | 0 | Wybicie |
| 18.2 | +0.08 | Drganie |
| 18.4 | 0 | Spokój |
| 23.1 | 0 | Kontakt przy brzegu |
| 23.2 | −0.18 | Ustąpienie |
| 23.4 | 0 | Wyrównanie |
| 24.4 | −0.14 | Napięcie |
| 25.1 | 0 | Wybicie |
| 25.2 | +0.09 | Drganie |
| 25.4 | 0 | Spokój |
| 31.1 | 0 | Kontakt |
| 31.2 | −0.25 | Przyjęcie |
| 32.2 | −0.10 | Utrzymanie |
| 33.2 | −0.10 | Bezruch |
| 33.4 | −0.20 | Napięcie |
| 34.1 | 0 | Wybicie |
| 34.2 | +0.10 | Drganie |
| 34.4 | 0 | Wygaszenie |
| 46.1 | 0 | Kontakt |
| 46.2 | −0.12 | Miękkie przyjęcie |
| 46.4 | 0 | Wyrównanie |
| 47.2 | −0.08 | Przygotowanie |
| 47.3 | 0 | Małe wybicie |
| 47.4 | +0.04 | Drganie |
| 48.1 | 0 | Spokój |

Amplitudy tafli są założeniem inscenizacyjnym. Trzeba sprawdzić, czy jej brzeg pozostaje wewnątrz obręczy.

## 4.6. Nici — `bebniak_nici`

Jeden wspólny obrót lokalny `RX`. Nici reagują z opóźnieniem na ruch korpusu.

| Takt.uderzenie | RX |
|---|---:|
| 1.1 | 0° |
| 4.4 | 1° |
| 6.4 | 3° |
| 7.4 | 4° |
| 8.4 | −3° |
| 9.3 | 0° |
| 10.4 | 1° |
| 12.2 | −2° |
| 13.1 | 0° |
| 16.4 | 2° |
| 18.2 | −3° |
| 19.2 | 0° |
| 23.3 | −4° |
| 24.4 | −2° |
| 25.2 | 3° |
| 26.2 | 0° |
| 28.4 | 2° |
| 30.3 | 0° |
| 32.3 | 2° |
| 33.2 | 0° |
| 34.2 | 4° |
| 35.1 | −2° |
| 36.1 | 0° |
| 40.4 | 1° |
| 41.2 | 0° |
| 46.4 | 1.5° |
| 47.4 | −1° |
| 48.4 | 0° |

Przy najważniejszych decyzjach nici uspokajają się. Sylwetka pozostaje czytelna.

## 4.7. Lampy — wszystkie sześć wahadeł

Nazwy części od `swiat_gaj_lampa_0_wahadlo` do `swiat_gaj_lampa_5_wahadlo`.

Obrót wokół istniejącego punktu zawieszenia. Ruch w płaszczyźnie XZ. Wartości w stopniach.

| Takt.uderzenie | L0 | L1 | L2 | L3 | L4 | L5 |
|---|---:|---:|---:|---:|---:|---:|
| 1.1 | −1.0 | 1.0 | 0.4 | −0.3 | 0.4 | −0.4 |
| 2.1 | 0 | 0 | 0 | 0 | 0 | 0 |
| 3.3 | 1.0 | −1.0 | −0.4 | 0.3 | −0.4 | 0.4 |
| 5.1 | 0 | 0 | 0 | 0 | 0 | 0 |
| 7.1 | −0.5 | 0.5 | 0.2 | −0.2 | 0.2 | −0.2 |
| 9.1 | 0 | 0 | 0 | 0 | 0 | 0 |
| 28.1 | 0 | 0 | 0 | 0 | 0 | 0 |
| 29.1 | −0.8 | 0.8 | 0 | 0 | 0 | 0 |
| 31.1 | 0 | 0 | 0 | 0 | 0 | 0 |
| 37.1 | −1.0 | 1.0 | 0 | 0 | 0 | 0 |
| 39.1 | 0 | 0 | 0 | 0 | 0 | 0 |
| 40.1 | 0.5 | −0.5 | 0 | 0 | 0 | 0 |
| 41.1 | 0 | 0 | 0 | 0 | 0 | 0 |
| 48.4 | 0 | 0 | 0 | 0 | 0 | 0 |

Wahnięcia L0 i L1 delikatnie podkreślają pustą przestrzeń. Lampy nie dotykają ognika.

## 4.8. Interpolacja

| Element | Interpolacja |
|---|---|
| Swobodny lot ognika | Parabola |
| Poziomy ruch podczas lotu | Liniowa |
| Powrót do domu | Łagodne hamowanie od 38.3 |
| Dobrowolny rozbieg | Bézier z wyraźnym zatrzymaniem |
| Przysiad | Bézier z wygaszeniem na dole |
| Wyprost | Rosnąca prędkość do chwili wybicia |
| Stopy podporowe | Stała pozycja w świecie |
| Nici i wahadła | Bézier bez przestrzelenia |
| Kamery statyczne | Stałe transformacje |
| Kamery prowadzące | Płynna zmiana celu |

Kontakt ognika i tafli należy liczyć w każdej klatce. Same klucze na uderzeniach nie wystarczą.

# 5. Trzy największe ryzyka

## Ryzyko 1. Bębniak wygląda jak przypadkowa trampolina

Widz może nie zauważyć momentu zrozumienia.

**Test animatiku**

Pokazać ujęcia 06–16 bez dźwięku. Zatrzymać film przed powrotem ognika.

Zapytać widza:

- Dlaczego Bębniak wcześniej odbijał ognik?
- Co odkrył?
- Dokąd teraz próbuje go wysłać?

Jeśli odpowiedzi są niejasne, wydłużyć bezruch w ujęciach 13 i 15 kosztem ruchu wewnątrz tych samych taktów. Zachować próbne ugięcie bez ognika.

## Ryzyko 2. Skala i geometria zasłaniają akcję

Nici mogą przeciąć tor ognika. Nogi mogą wejść w lampy. Przy brzegu ognik może wyglądać na bezpieczny.

**Test animatiku**

Wykonać podgląd z kamery, z góry i z boku. Nałożyć obrys tafli oraz trajektorię ognika.

Sprawdzić szczególnie:

- `8.4` — pozycję wszystkich nóg względem L0.
- `23.1` — odległość ognika od obręczy.
- `32.2` — zasięg przegubów w najgłębszym przysiadzie.
- `34.1–39.1` — przejście ognika między nićmi.
- `46.1` — zgodność kontaktu z obniżoną taflą.

W ujęciu 12 odległość do krawędzi wynosi 96 cm. Trzeba porównać ją z rzeczywistym promieniem ognika.

To najważniejsza techniczna niewiadoma. Dostarczony opis nie zawiera pełnej geometrii ognika, nici i przegubów.

## Ryzyko 3. Ostatni skok wygląda jak kolejny wypadek

Wtedy puenta znika. Widz uzna ratunek za nieskuteczny.

**Test animatiku**

Pokazać osobno ujęcia 01–05 i 18–21. Bez muzyki. Bez objaśnienia historii.

Zapytać, czym różnią się oba spadki.

Widz powinien zauważyć trzy rzeczy:

1. Ognik naprawdę odzyskał swoje miejsce.
2. Sam postanowił je opuścić.
3. Bębniak przygotował się przed kontaktem.

Jeżeli drugi spadek pozostaje nieczytelny, zwiększyć cofnięcie ognika w `42.3` i zaakcentować pauzę przed skokiem.

Nie zmieniać ostatniego ustawienia kamery.

---

**Ostatni obraz filmu:** mokra tafla, odbite światło i mały ognik wracający po kolejnym podskoku. Bębniak spokojnie czeka.

Teraz obaj wiedzą, co będzie dalej.
