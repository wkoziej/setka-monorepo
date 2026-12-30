# „Jeszcze kawałek” – scenariusz

Scenariusz napisał Codex (Astra). W ujęciach mogą być drobne zmiany: obowiązuje `sceny.py`.

**Katalog** `jeszcze-kawalek`
**Gatunek** Ciepła komedia fizyczna
**Świat** `swiat_gaj`
**Trudność** ★★★

## Historia w czterech zdaniach

Pędziwiatr chce pohuśtać się z dzieckiem na ogromnej drewnianej huśtawce w gaju. Jest tak ciężki, że jego koniec deski leży na ziemi, a dziecko tkwi wysoko w powietrzu. Postanawia powoli podjeżdżać do środka, aż znajdzie miejsce, w którym oboje będą mogli się huśtać. Kiedy osiągają idealną równowagę, okazuje się, że dziecku wystarczy przesunąć się o kilka centymetrów, żeby podrzucać wielkiego Pędziwiatra do góry i opuszczać go na dół.

**Zdanie widza**

„Teraz to maluch go huśta!”

## Obsada

| Obiekt | Rola |
|---|---|
| `jezdziec` | Ciężki pasażer |
| `dziecko` | Maleńki pasażer, który ostatecznie przejmuje kontrolę |
| `belka` | Szeroka drewniana huśtawka |
| `kula` | Wielka nieruchoma kula podpierająca belkę |
| `muszla` | Obserwatorka siedząca przy podstawie huśtawki |
| `sadzonka` | Nieruchoma roślina z prawej strony, obiekt pętli |

Sześć obiektów. Lampy i roślinność gaju pozostają częścią świata.

## Plan sceny z góry

```text
                            +y
                             ↑

 y=9                                        SADZONKA
                                                ♧

 y=0   ┌──────────────────────────────────────────┐
       │     P →               ●              D   │
       └──────────────────────────────────────────┘
          −12       −6         0       6       12

 y=-5                         MUSZLA

                             KAMERA
```

### Plan początkowy

| Obiekt | Pozycja | Skala / wymiary |
|---|---|---|
| `belka` | `(0,0,2.6)` | 32 × 5,6 × 0,6 m |
| `kula` | `(0,0,1.15)` | Promień 1,15 m |
| P | Lokalnie `(-10,0,0.3)` względem belki | 1,00 |
| D | Lokalnie `(13,0,0.3)` względem belki | 0,90 |
| `muszla` | `(0,-5,0)` | 1,10 |
| `sadzonka` | `(17,9,0)` | 1,50 |
| `swiat_gaj` | `(0,0,0)` | 1,00 |

Belka obraca się wokół osi y przechodzącej przez `(0,0,2.6)`. Stoi na nieruchomej kuli. P i D dziedziczą orientację belki, a ich własny ruch odbywa się wzdłuż jej lokalnej osi x.

Początkowy kąt belki wynosi około −8,3°. Lewy koniec spoczywa na ziemi, prawy znajduje się ponad 4,5 m wyżej.

### Widok z boku

```text
Początek

                                         D
                                      __/
                              _______/
                      _______/
        P      ______/
   _____/_____/
                    ●
────────────────────────────────────────────


Równowaga

                   P                    D
    ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
                    ●
────────────────────────────────────────────


Puenta

              P
    ━━━━━━━━╲
             ╲________________________ D
                    ●
────────────────────────────────────────────
```

Rysunki pokazują kierunek przechyłu. W realizacji belka zawsze pozostaje jedną sztywną, prostą bryłą.

## Pora i paleta

**Bardzo wczesny, letni świt.** W gaju unosi się różowa mgła, wśród konarów nadal widać przygaszone szklane lampy. Słońce jeszcze nie weszło ponad korony drzew.

| Kolor | HEX | Zastosowanie |
|---|---|---|
| Jagodowy granat | `#343450` | Konary i głęboki cień |
| Wrzos | `#867598` | Daleka roślinność |
| Brzoskwiniowa mgła | `#E4AAA0` | Tło |
| Chłodna mięta | `#89BDA9` | Trawa i liście |
| Miodowe drewno | `#C88B4D` | Huśtawka |
| Ciepła perła | `#F1D8AB` | Kontur postaci i szklane lampy |

Miękkie światło z tyłu i z lewej. Przednia krawędź deski jest jasna na całej długości. Kąt jej nachylenia powinien być czytelny nawet na pomniejszonej miniaturze.

## Ujęcia

| Nazwa | Takty | Zdarzenia i uderzenia | Kamera | Światło |
|---|---:|---|---|---|
| `zylka` | 5 | 1.1 makro jasnego nerwu nieruchomego liścia Sadzonki. 1.2–3.4 odjazd odkrywa wysoko siedzące D. 4.1 pojawia się cała ukośna belka. 4.3 P spogląda w górę ku D. 5.1 D pochyla się ku niemu. | Od `(17,5,7.5) → (17,9,7.5)`, 40 mm, do `(0,-45,10) → (0,1,4.5)` | Miętowy liść, brzoskwiniowa mgła za gajem |
| `na_dole` | 6 | 1.1 P wykonuje krótki przechył pojazdu do tyłu. 1.3 opada. 2.1 belka pozostaje na ziemi. 3.1 D przesuwa się w stronę własnego końca. 4.1 pochyla się do przodu. 5.1 P powtarza przechył. 5.3–6.4 oboje patrzą na siebie z przeciwnych końców. | `(0,-41,5.5) → (0,0,4.2)`, 38 mm | Kontur obu sylwetek, mocny cień na lewym końcu |
| `podpora` | 6 | 1.1 P patrzy na leżący koniec deski. 2.1 przenosi wzrok na kulę. 2.3 Muszla u podstawy wysuwa rogi ku P. 3.1 P ogląda odległość dzielącą go od podpory. 4.1 podjeżdża o metr. 4.3 belka nadal leży. 5.1–6.4 hełm obraca się od kuli do D. | `(-6,-27,4.8) → (-3,0,3.4)`, 38 mm, następnie lekki odjazd | Perłowa krawędź kuli, wyraźny styk z deską |
| `blizej` | 6 | 1.1 P rusza ku środkowi. 2.1 osiąga lokalne x = −7. 3.1 zatrzymuje się i patrzy na D. 3.3 nic. 4.1 podjeżdża do x = −5. 5.1 ponownie zatrzymuje się. 5.3 D pochyla się ku P. 6.1 P rusza jeszcze dalej. | `(0,-43,6.5) → (0,0,4.5)`, 39 mm | Ta sama jasność obu końców, stałe tło |
| `odrobina` | 7 | 1.1 P dociera do x = −3. 2.1 wolno przesuwa się do x = −2. 3.1 lewy koniec drży i po raz pierwszy odrywa się od ziemi. 3.3 P hamuje. 4.1 deska opada. 4.3 P przysuwa się o ćwierć koła. 5.1–6.4 belka powoli się prostuje. 7.1 osiąga poziom. | `(0,-42,4.6) → (0,0,3.8)`, 40 mm | Wąski pasek jasnej ziemi pojawia się pod lewym końcem |
| `rowno` | 5 | 1.1–2.4 zupełna równowaga. P i D patrzą na siebie. 3.1 D przesuwa się w prawo o około 25 cm. 3.3 lewy koniec delikatnie się podnosi. 4.1 P odchyla hełm ku D. 4.3 D cofa się o tę samą odległość. 5.1 belka wraca do poziomu. | `(0,-38,5.3) → (1,0,4)`, 36 mm | Jasna pozioma krawędź belki na tle ciemnej trawy |
| `malutki` | 8 | 1.1 D przesuwa się ku końcowi. 1.3–2.4 P unosi się. 3.1 D pełznie z powrotem. 3.3–4.4 P opada. 5.1 D powtarza ruch odrobinę szybciej. 5.3–6.4 P jedzie w górę, nieruchomy względem deski. 7.1 D przesuwa się do środka. 7.3–8.4 P zjeżdża w dół. Muszla śledzi bohaterów rogami. | `(0,-45,5.7) → (0,0,4.4)`, 40 mm, kamera nieruchoma | Ciepła linia belki, niezmienny horyzont |
| `jeszcze` | 5 | 1.1 D zatrzymuje się. P pozostaje na dole. 1.3 P wykonuje krótki, proszący skłon hełmu ku D. 2.1 D przesuwa się dosłownie odrobinę. 2.3–3.1 ogromny pojazd ponownie jedzie do góry. 3.3 kamera opuszcza huśtawkę. 4.1–5.3 najazd na liść. 5.4 zatrzymanie. | Od `(0,-43,7) → (0,1,4.5)` do początkowego makra, 40 mm | Miętowy detal liścia w identycznym świetle |
| **Suma** | **48** | **2880 klatek** | | |

## Mechanika huśtawki

Tu warto szczególnie pilnować dysproporcji. Dziecko powinno siedzieć prawie na samym końcu belki. Pędziwiatr pod koniec filmu powinien wyglądać, jakby niemal siedział na podporze.

Przyjąłem umowny stosunek mas **8:1**. Przy dziecku znajdującym się 13 m od osi pozycja równowagi środka ciężkości P wypada około 1,625 m od osi.

| Stan | Lokalne x środka ciężkości P | Lokalne x dziecka | Kąt belki |
|---|---:|---:|---:|
| Początek | −10,00 | 13,00 | −8,3° |
| Pierwsza próba | −7,00 | 13,00 | −8,3° |
| Druga próba | −5,00 | 13,00 | −8,3° |
| Blisko podpory | −2,00 | 13,00 | −8,3° |
| Równowaga | −1,625 | 13,00 | 0° |
| Dziecko na zewnątrz | −1,625 | 13,35 | do +7° |
| Dziecko do środka | −1,625 | 12,65 | do −7° |

To punkty reżyserskie dla animacji. Wychylenie wynika z narastającego przez chwilę momentu siły, z bezwładnością i łagodnym wyhamowaniem przy końcach ruchu. Dziecko zaczyna się poruszać przed zmianą kierunku belki.

Przy takim ustawieniu największy ruch wykonują wolne końce deski. Sam P, będący blisko osi, unosi się stosunkowo niewiele. Komizm wzmacnia obrót jego długiego pojazdu i wysoko położonego hełmu.

**Najważniejszy moment reżyserski:** w ujęciu `malutki` przez pełne osiem taktów kamera ani razu nie zmienia położenia. Widz ma czas porównać maleńki ruch dziecka, ogromną długość deski i bezradną powagę Pędziwiatra.

## Trzy ryzyka

| Ryzyko | Rozwiązanie |
|---|---|
| Niewielki ruch dziecka pozostaje niezauważalny | Na desce przy jego końcu namalować dwie poprzeczne jasne kreski. D przekracza jedną z nich przed każdym przechyłem. |
| Pędziwiatr stojący blisko osi prawie się nie unosi | Zachować pełny profil długiego pojazdu, wyraźny obrót hełmu razem z belką oraz widoczny w kadrze jej daleki lewy koniec. Nie dodawać niezależnego pionowego podskoku. |
| Koła i muszla dziecka odrywają się od powierzchni podczas obrotu | Oba modele prowadzić w lokalnym układzie belki, z wysokością wyliczoną od jej górnej płaszczyzny. Obrót kół wynika wyłącznie z jazdy względem drewna. |
