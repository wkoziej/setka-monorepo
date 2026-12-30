# „W chowanego” – scenariusz

Scenariusz napisał Codex (Astra). W ujęciach mogą być drobne zmiany: obowiązuje `sceny.py`.

**Katalog** `w-chowanego`
**Gatunek** Komedia sytuacyjna, pantomima
**Świat** `swiat_rownina`
**Trudność** ★☆☆

## Historia w czterech zdaniach

Pędziwiatr bawi się z dzieckiem w chowanego i chce ukryć się za trzema wysokimi deskami na pustej równinie. Deski stoją tak daleko od siebie, że zza każdej wystaje większa część jego pojazdu. Pędziwiatr postanawia zsunąć je razem, tworząc wielką, szczelną ścianę. Kiedy wreszcie chowa się za nią i zadowolony odwraca głowę, odkrywa, że dziecko już tam na niego czeka.

**Zdanie widza**

„Przecież on mu sam pokazał, gdzie się schowa!”

## Obsada

| Obiekt | Rola |
|---|---|
| `jezdziec` | Pędziwiatr, wyjątkowo pracowity uczestnik zabawy |
| `dziecko` | Mały poszukiwacz z czerwonymi rogami |
| `deska_a` | Pierwsza, zdecydowanie za wąska kryjówka |
| `deska_b` | Druga część przyszłej ściany |
| `deska_c` | Nieruchomy koniec ściany |
| `profil` | Kamienna twarz na skraju polany, obiekt zamykający pętlę |

Sześć obiektów. Deski są grubymi, nieco krzywymi płytami z jasnego drewna, z ciemnymi dolnymi krawędziami. Każda ma szeroką, płaską stopę stanowiącą część tej samej bryły.

## Plan sceny z góry

```text
                       +y
                        ↑

 y=10                              PROFIL
                                     ◉

 y=4           docelowa kryjówka
               ┌─────────────────┐
               │     P       D   │
               └─────────────────┘

 y=0       A          B          C
          ━━━━       ━━━━       ━━━━

 y=-5   P →                             D

             −10       0        10       → +x

                       KAMERA
```

| Obiekt | Pozycja początkowa | Skala / wymiary | Ruch |
|---|---|---|---|
| P | `(-17,-5,0)` | 1,00 | Przód +x |
| D | `(13,-5,0)` | 0,85 | Początkowo patrzy w lewo |
| Deska A | `(-9,0,0)` | 4 × 0,65 × 8,8 m | Przesunięcie do x = −3 |
| Deska B | `(-2,0,0)` | 4 × 0,65 × 8,8 m | Przesunięcie do x = 1 |
| Deska C | `(5,0,0)` | 4 × 0,65 × 8,8 m | Nieruchoma |
| `profil` | `(13,10,0)` | 1,65 | Całkowicie nieruchomy |
| `swiat_rownina` | `(0,0,0)` | 1,00 | Nieruchomy |

Po zsunięciu ściana zajmuje od x = −5 do x = 7. Ma 12 m szerokości i 8,8 m wysokości. Pędziwiatr mieści się za nią z niewielkim zapasem.

Dziecko przechodzi przez ostatnią szczelinę, zanim deski B i C zetkną się ze sobą. Pędziwiatr jest wtedy po przeciwnej stronie pierwszej deski i patrzy na wykonywaną pracę.

## Pora i paleta

**Późny wiosenny poranek** po lekkim deszczu. Równina ma jasną, niemal porcelanową powierzchnię. Odległe skały są blade i miękkie.

| Kolor | HEX | Zastosowanie |
|---|---|---|
| Mleczna pistacja | `#C9D7AC` | Ziemia |
| Pudrowy błękit | `#A1C9D1` | Niebo |
| Jasny dąb | `#D8B477` | Deski |
| Suszona śliwka | `#61485A` | Cienie |
| Kredowa biel | `#EFE6CE` | Kamienny Profil |
| Poziomkowa czerwień | `#CA3930` | Rogi dziecka |

Światło słoneczne z lewej strony, wysoko nad sceną. Cienie desek padają w głąb, dzięki czemu nie przykrywają pracy Pędziwiatra.

## Ujęcia

| Nazwa | Takty | Zdarzenia i uderzenia | Kamera | Światło |
|---|---:|---|---|---|
| `nos` | 5 | 1.1 nieruchomy detal nosa kamiennego Profilu. 1.2–3.4 odjazd odsłania trzy deski. 4.1 P i D patrzą na siebie. 4.3 D odwraca się do Profilu. 5.1 P rusza w stronę desek. | Od `(13,5,6) → (13,10,6)`, 45 mm, do `(0,-43,10) → (0,2,4.5)` | Kremowe światło na kamieniu, łagodne cienie |
| `wystaje` | 6 | 1.1 P objeżdża A z lewej. 2.3 zatrzymuje się za nią. 3.1 z jednej strony wystaje przód, z drugiej cały tył. 4.1 przesuwa się w prawo. 5.1 chowa przód, odsłaniając tył. 6.1 D zaczyna się odwracać. | `(-7,-27,4.8) → (-7,1,3.8)`, 40 mm | Jasny kontur pojazdu na obu krawędziach deski |
| `tutaj` | 6 | 1.1 P przejeżdża za B. 2.1 zatrzymuje się, patrzy na wystający pojazd. 3.1 przejeżdża za C. 4.1 identyczny rezultat. 5.1 D podchodzi do wystającego nosa. 5.3 P wysuwa się zza deski i patrzy na D. | `(1,-34,5.5) → (0,1,4)`, 38 mm | Równy jasny plan, czerwone rogi czytelne pod nosem |
| `pomysl` | 5 | 1.1 D ponownie odwraca się do Profilu. 2.1 P patrzy na A. 2.3 na B. 3.1 na C. 3.3 wraca wzrokiem do obu szczelin. 4.1–5.4 objeżdża lewy koniec szeregu i ustawia nos przy bocznej krawędzi A. | `(-3,-35,12) → (-2,1,3.5)`, 38 mm | Jasne pasy ziemi między deskami |
| `razem` | 7 | 1.1 nos P dotyka A. 2.1 A zaczyna sunąć. 3.1 A dotyka B. 3.3 krótki przechył P pod zwiększonym ciężarem. 4.1 obie deski jadą razem. 5.1 D odwraca się. 5.3 dostrzega malejącą szczelinę. 6.1–7.4 podpełza do niej. | `(-3,-40,7) → (-3,0,4)`, 36 mm | Cienka jasna krawędź styku desek, jednorodny cień |
| `szczelina` | 7 | 1.1 D zaczyna przechodzić między B i C. 2.1 czerwone rogi znikają za deską. 3.1 znika muszla. 4.1 P dopchał deski do końca. 4.3 ostatni przechył pojazdu. 5.1 odjeżdża od ściany. 6.1 ogląda jej całą szerokość. 7.1 zadowolony skłon hełmu ku własnej kryjówce. | `(1,-32,7.5) → (0,0,3.7)`, 35 mm | Ostatni cienki pasek jasnej ziemi znika między deskami |
| `schowany` | 7 | 1.1 P wycofuje się w lewo. 2.1 objeżdża koniec ściany. 3.1–4.4 wjeżdża za nią. 5.1 znika ostatni kawałek pojazdu. 5.3–7.4 nieruchoma, pusta ściana przez ponad pięć sekund. | `(0,-32,4.2) → (1,0,4.1)`, 42 mm | Spokojny, płaski front ściany |
| `znalazlem` | 5 | 1.1 kamera podnosi się nad ścianę. 2.1 odsłania P, a obok niego D. 2.3 P odwraca hełm ku dziecku. 3.1 D wykonuje malutki skłon w stronę P. 3.3 oboje pozostają nieruchomi. 4.1–5.3 najazd na Profil. 5.4 zatrzymanie. | Od `(0,-25,17) → (1,4,3)`, przez `(1,-8,24) → (1,4,2)`, do początkowego makra, 45 mm | Jasna górna krawędź ściany i identyczny detal kamienia |
| **Suma** | **48** | **2880 klatek** | | |

**Najważniejszy moment reżyserski:** w ujęciu `szczelina` widz musi zobaczyć, jak dziecko przechodzi na drugą stronę. Dzięki temu podczas długiego oglądania pustej ściany już wie, co za chwilę odkryje Pędziwiatr.

## Trzy ryzyka

| Ryzyko | Rozwiązanie |
|---|---|
| Dziecko ginie za deskami zbyt wcześnie | Zostawić 2,5–3 m szczeliny na początku jego przejścia. Ruch B zwolnić do momentu zniknięcia muszli. |
| Deski wyglądają, jakby poruszały się samodzielnie | Po pierwszym kontakcie obliczać x deski A z pozycji nosa P, a po drugim kontakcie x deski B z krawędzi A. |
| Finałowy ruch kamery zasłania dziecko górną krawędzią ściany | Odsuwać kamerę od osi ściany w stronę +y podczas podnoszenia. D ustawić przy prawym końcu pojazdu, z czerwonymi rogami na jasnym tle. |
