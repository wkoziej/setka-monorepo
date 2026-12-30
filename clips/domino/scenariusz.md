# „Domino” – scenariusz

Scenariusz napisał Codex (Astra). W ujęciach mogą być drobne zmiany: obowiązuje `sceny.py`.

**Katalog** `domino`
**Gatunek** Burleska mechaniczna
**Świat** `swiat_aleja`
**Trudność** ★★☆

## Historia w czterech zdaniach

Pędziwiatr chce przewrócić rząd ogromnych drewnianych kostek domina, na którego końcu stoi nieruchomy Kolos. Jego pojazd dotyka pierwszej kostki tak nisko, że zamiast się przewrócić, kostka przesuwa się po gładkiej drodze. Pędziwiatr postanawia pchać dalej, aż zsuwa wszystkie kostki w jeden potężny, pionowy pakiet. Pakiet ledwie dotyka pięści, na której stoi Kolos, i jedynym przewróconym elementem całego domina zostaje Kolos.

**Zdanie widza**

„Wszystkie stoją. Tylko ten na końcu się przewrócił!”

## Obsada

| Obiekt | Rola |
|---|---|
| `jezdziec` | Pędziwiatr, inicjator wielkiego widowiska |
| `kostka_1` | Pierwsza kostka domina |
| `kostka_2` | Druga kostka domina |
| `kostka_3` | Trzecia kostka domina |
| `kostka_4` | Ostatnia kostka domina |
| `kolos` | Największa i najmniej stabilna kostka |
| `zarnik` | Nieruchoma kamienna dekoracja przy drodze, obiekt pętli |

Siedem obiektów. Kostki są grubymi drewnianymi deskami z namalowanymi kremowymi kropkami, poprzecznym nacięciem i zaokrąglonymi rogami. Wszystkie mają ten sam wzór na widocznej od kamery powierzchni.

Kolos powinien wyglądać od początku jak ostatni element szeregu. Jego prostokątny tors powtarza proporcje drewnianych kostek, a okrągłe barki przypominają kropki.

## Plan sceny z góry

```text
                           +y
                            ↑

 y=11       ŻARNIK
               ◉

 y=0    P →      1     2     3     4       KOLOS
                ▐     ▐     ▐     ▐          █
                                              █
                                              └────→ upadek

       −20     −10     0     10              20      → +x

                          KAMERA
```

| Obiekt | Pozycja początkowa | Skala / wymiary |
|---|---|---|
| P | `(-21,0,0)` | 1,00 |
| Kostka 1 | `(-11,0,0)` | 1,4 × 4,8 × 7,5 m |
| Kostka 2 | `(-5,0,0)` | 1,4 × 4,8 × 7,5 m |
| Kostka 3 | `(1,0,0)` | 1,4 × 4,8 × 7,5 m |
| Kostka 4 | `(7,0,0)` | 1,4 × 4,8 × 7,5 m |
| `kolos` | `(14,0,0)` | 1,65, wysokość około 11,8 m |
| `zarnik` | `(-14,11,0)` | 1,25 |
| `swiat_aleja` | `(0,0,0)` | `(1.55,1,1)` |

Poszerzona aleja daje Kolosowi miejsce na upadek bez kolizji z korzeniami drzew.

Kostki mają boczne powierzchnie skierowane do widza i szerokość 4,8 m w głąb sceny. Kropki znajdują się również na ich węższych bokach. W kilku ujęciach kamera odchyla się od osi o około 20°, żeby pokazać szerokie powierzchnie.

Po zsunięciu kostek ich środki są oddalone o 1,4 m. Cały pakiet ma 5,6 m długości, zachowuje wysokość 7,5 m i przesuwa się jako jedna grupa.

Kolos stoi z ramionami lekko odsuniętymi od torsu. Jego dolna pięść musi być czytelna w prześwicie pod korpusem. Końcową pozycję pakietu wyznacza rzeczywista powierzchnia tej pięści.

## Pora i paleta

**Suche, późnojesienne południe.** Korony drzew mają kolor starego mosiądzu, droga jest bardzo jasna, a głębokie szczeliny pomiędzy jej płytami przypominają linie narysowane na podłodze warsztatu.

| Kolor | HEX | Zastosowanie |
|---|---|---|
| Kreda | `#DDD4B7` | Kamienne płyty |
| Stary mosiądz | `#AB782A` | Korony drzew |
| Ciemny bakłażan | `#42283B` | Kostki |
| Kość | `#F2DBAD` | Kropki |
| Oksydowana miedź | `#47796E` | Kolos |
| Blady lawendowy | `#B8B4CD` | Daleki plan |

Główne światło z prawej strony, lekko od tyłu. Cienie kostek padają w lewo. Podczas zsuwania regularne paski cienia łączą się w jeden duży prostokąt.

## Ujęcia

| Nazwa | Takty | Zdarzenia i uderzenia | Kamera | Światło |
|---|---:|---|---|---|
| `kropka` | 5 | 1.1 makro okrągłego kamiennego elementu Żarnika. 1.2–3.4 odjazd odsłania podobne kropki na kostkach. 4.1 widać cały szereg i Kolosa. 4.3 P wjeżdża z lewej. 5.1 zatrzymuje się przed pierwszą kostką. | Od `(-14,6,4.5) → (-14,11,4.5)`, 42 mm, do `(-3,-55,12) → (-1,1,5)` | Jasne kropki, ciemne i regularne szczeliny |
| `szereg` | 6 | 1.1 P patrzy na szczyt kostki 1. 2.1 kamera prowadzi wzrok wzdłuż kolejnych kostek. 3.1–4.1 Kolos prostuje `kolos_tulow`, układając się dokładnie jak one. 4.3 P spogląda ponownie na pierwszą. 5.1 wycofuje się o długość koła. 6.1 rusza. | `(-15,-35,9) → (1,0,5)`, 35 mm, powolna panorama | Wąskie plamy na każdej szerokiej ściance |
| `nie_chce` | 6 | 1.1 pierwszy kontakt. 1.3 kostka lekko wychyla się o 2°. 2.1 wraca do pionu i przesuwa się o pół metra. 3.1 P cofa się. 4.1 drugi kontakt. 4.3 kostka sunie o kolejny metr. 5.1 P zatrzymuje się. 5.3–6.4 patrzy od jej podstawy aż do górnej krawędzi. | `(-12,-25,4.8) → (-11,0,3.7)`, 42 mm | Kontur nosa P na jasnej dolnej krawędzi kostki |
| `do_konca` | 5 | 1.1 P zerka wzdłuż całego szeregu na Kolosa. 2.1 wsuwa nos pod wystający dolny rant pierwszej kostki. 2.3 przechyla się do przodu. 3.1–4.4 pcha już bez cofania. 5.1 kostka 1 uderza w kostkę 2. 5.3 obie drżą i pozostają pionowe. | `(-8,-34,6) → (-6,0,4)`, 38 mm | Dwa osobne cienie łączą się w jeden |
| `dwie` | 7 | 1.1 P oraz dwie kostki ruszają jako grupa. 2.1–3.4 coraz wolniejszy przejazd. 4.1 kontakt z trzecią. 4.3 wszystkie trzy wykonują minimalny wspólny przechył. 5.1 wracają do pionu. 5.3 P patrzy w górę, czeka na upadek. 6.3–7.4 znów pcha. | Od `(-8,-36,6.5)` do `(0,-36,6.5) → (0,0,4)`, 38 mm | Boczne światło utrzymuje rozdzielenie trzech brył |
| `cztery` | 7 | 1.1–2.4 trzy kostki docierają do czwartej. 3.1 uderzenie. 3.3 krótkie wychylenie całego pakietu o 3°. 4.1 P podnosi hełm. 4.3 wszystkie kostki prostują się. 5.1 P opuszcza hełm. 5.3–7.4 cztery kostki suną ku Kolosowi. | `(1,-44,7.5) → (5,0,5.3)`, 37 mm | Podkreślone cztery górne krawędzie, ciężki cień u dołu |
| `ostatnia` | 7 | 1.1 pakiet zbliża się do pięści Kolosa. 2.1 delikatny kontakt. 2.3 P zatrzymuje koła. 3.1–3.4 zupełna cisza ruchowa. 4.1 Kolos przechyla się o 4°. 4.3 ramiona unoszą się. 5.1 przechył osiąga 15°. 5.3–6.4 Kolos przewraca się w prawo. 7.1 krótki ciężki osiad po upadku. Kostki nadal stoją. | `(9,-52,8) → (10,0,5.5)`, 36 mm, kamera nieruchoma | Ciepły kontur Kolosa przeciw chłodnej głębi alei |
| `stoja` | 5 | 1.1 P wycofuje się o metr. 1.3 ogląda pionowy pakiet. 2.1 kieruje hełm ku leżącemu Kolosowi. 2.3 Kolos podnosi jedno `kolos_przedramie_l`, po czym ciężko je opuszcza. 3.1 wspólna nieruchoma kompozycja. 3.3–5.3 powrót do Żarnika. 5.4 makro. | Od `(6,-48,9) → (7,0,4.5)` do początkowego makra, 42 mm | Powrót do miękkiego światła kamiennej kropki |
| **Suma** | **48** | **2880 klatek** | | |

### Mechanika upadku

Najpierw przesuwa się dolna pięść Kolosa. Przez krótką chwilę jego tors pozostaje niemal na miejscu. Dopiero potem zaczyna obracać się cała sylwetka.

| Uderzenie ujęcia `ostatnia` | Położenie Kolosa |
|---|---|
| 2.1 | Kontakt |
| 2.3 | Pięść przesunięta o 0,25 m |
| 4.1 | 4° |
| 5.1 | 15° |
| 5.3 | 30° |
| 6.1 | 56° |
| 6.3 | 79° |
| 6.4 | Kontakt barku z ziemią |
| 7.1 | Osiad |

Obrót całego modelu uzupełniają obroty istniejących `kolos_ramie_l`, `kolos_ramie_p`, `kolos_noga`, `kolos_golen` i `kolos_piesc`. Moment zetknięcia barku z podłożem wyznacza końcowy kąt.

**Najważniejszy moment reżyserski:** upadek Kolosa powinien odbyć się w jednym szerokim, nieruchomym kadrze. Pędziwiatr po lewej, cztery idealnie pionowe kostki pośrodku i przewracający się olbrzym po prawej.

## Trzy ryzyka

| Ryzyko | Rozwiązanie |
|---|---|
| Widz bierze kostki za zwykły płot | Wyraźne kropki i poprzeczne nacięcia. Pierwsze ujęcie po odjeździe pokazuje ich szerokie powierzchnie z ukosa. |
| Popychanie wygląda niewiarygodnie | Niski punkt kontaktu, śliska jasna podstawa i coraz wolniejszy ruch wraz ze wzrostem liczby kostek. Każde dołączenie kolejnej kostki poprzedza widoczny styk. |
| Kolos zapada się w ziemię podczas upadku | Obrót względem dolnej pięści, następnie korekta wysokości całego modelu według najniższego punktu barku i ramienia. Sprawdzić sylwetkę przy 30°, 60° i 80°. |
