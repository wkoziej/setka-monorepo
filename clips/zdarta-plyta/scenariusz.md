# „Zdarta płyta” – scenariusz

Scenariusz napisał Codex (Astra). W ujęciach mogą być drobne zmiany: obowiązuje `sceny.py`.

**Zmiany w filmie:** cały film dzieje się na scenie w namiocie. Orkiestra stoi na balkonie, a Pędziwiatr wjeżdża na płytę po pochylni z desek. W finale igła gra na jego hełmie. Pierwszy i ostatni kadr to papierowa tarcza nad sceną; bramy nie ma.

**Katalog:** `zdarta-plyta`
**Gatunek:** muzyczny absurd, mechaniczny slapstick
**Pora:** upalne popołudnie, przedstawienie w namiocie
**Światy:** `swiat_namiot`, `swiat_przepasc`

## Historia

Pędziwiatr przyjeżdża na koncert ogromnego gramofonu zbudowanego z Bębniaka i Cysterny. Igła Cysterny zacina się, przez co orkiestra bez końca powtarza ten sam niezgrabny ukłon. Pędziwiatr postanawia przesunąć całą Cysternę o kilka centymetrów. Muzyka rusza dalej, lecz teraz igła trafia w środek płyty i gramofon zaczyna obracać całym Pędziwiatrem.

**Zdanie widza:** „Naprawił gramofon i sam został płytą!”

## Obsada — 7 obiektów

| Obiekt | Rola |
|---|---|
| `bebniak` | Ogromny żywy gramofon, jego tafla jest płytą |
| `cysterna` | Ramię gramofonu z czarną igłą |
| `basetla` | Pierwsza solistka |
| `gitary` | Sekcja rytmiczna |
| `lutnie` | Trzy chóralne solistki |
| `zyrandol` | Papierowe dekoracje sceny |
| `brama` | Portal estrady, za którym widać przepaść |

## Inscenizacja

To jedno przedstawienie w namiocie rozstawionym na krawędzi przepaści. Ściany z tkaniny widać w ujęciach frontalnych. Przez szerokie wejście za sceną widać turkusową mgłę i odległe iglice.

Bębniak stoi pośrodku. Cysterna po prawej, przodem w stronę dodatniego X. Dzięki temu jej fabryczne ramię wyciąga się w lewo, idealnie nad taflę Bębniaka.

```text
         lutnie     basetla     gitary
                ┌── BRAMA ──┐

                       igła ─────┐
                   ↙             │
               BĘBNIAK       CYSTERNA
                                  ↑
                                  P

                    kamera
```

Tafla Bębniaka znajduje się na wysokości około 5,75 m, a końcówka wysięgnika Cysterny w pozycji spoczynkowej około 6,25 m. Modele już w naturalnej skali są zaskakująco bliskie konfiguracji gramofonu.

W końcówce Pędziwiatr wjeżdża na taflę po krótkim, umownym torze wznoszącym się, widocznym z boku. Jego pojazd jest w tym filmie odpowiednio pomniejszony względem Bębniaka.

## Motyw ruchowy

Zacięcie gramofonu ma charakterystyczną, natychmiast rozpoznawalną frazę trwającą dwa takty.

| Uderzenie | Ruch |
|---|---|
| 1.1 | Basetla zaczyna głęboki ukłon |
| 1.3 | Gitary pochylają się za nią |
| 2.1 | Lutnie wychylają się do przodu |
| 2.3 | Igła przeskakuje na zewnątrz |
| 2.4 | Wszystkie instrumenty gwałtownie wracają do pozycji początkowej |

Za każdym razem powtarza się dokładnie ten sam fragment ruchu. Powtórzenie jest tu przeszkodą fabularną. Po naprawie instrumenty po raz pierwszy kończą ukłon i przechodzą do kolejnej figury.

## Ujęcia

| Nazwa | Takty | Świat | Obiekty | Zdarzenie, uderzenia i części | Kamera | Światło |
|---|---:|---|---|---|---|---|
| `rowek` | 5 | namiot | bebniak, cysterna, zyrandol | Odkrywamy gramofon. 1–2 odjazd od ciemnej plamy na `bebniak_tafla`, 3.1 pojawia się końcówka `cysterna_ramie`, 4.1 ramię opada, 5.1 tafla zaczyna się obracać. | Od makro do lekko podwyższonego półzbliżenia | Gorące światło przesiane przez płótno |
| `koncert` | 6 | namiot | bebniak, cysterna, basetla, gitary, lutnie, P | Zaczyna się przedstawienie. 1.1 `basetla_korpus` pochyla się, 2.1 `gitary_0` odpowiada, 3.1 `lutnie_0–2` rozchylają się wachlarzem, 4.1 P wjeżdża, 5.1 zatrzymuje się, 6.1 igła dochodzi do ciemnej plamy. | Szeroka nieruchoma, orkiestra ponad taflą | Kremowe płótno i miedziane kontury |
| `zaciecie` | 6 | przepasc | bebniak, cysterna, basetla, gitary, lutnie | Koncert wpada w powtórzenie. Takty 1–2, 3–4 i 5–6 to trzy identyczne wykonania opisanej frazy. `cysterna_ramie` każdorazowo wraca do tej samej pozycji. | Frontalna, igła duża w centrum, instrumenty za nią | Turkusowa mgła za ciemną orkiestrą |
| `jeszcze_raz` | 5 | namiot | P, bebniak, cysterna, gitary, lutnie | P rozpoznaje przyczynę. 1–2 kolejne zacięcie, 3.1 P rusza w stronę igły, 3.3 pochyla się `gitary_0`, 4.3 igła ponownie odskakuje tuż przed P, 5.1 P zatrzymuje się przy kole Cysterny. | Niska, statyczna, koło, P i igła tworzą trójkąt | Żółty bok Cysterny, ciemny spód bębna |
| `odrobinke` | 7 | namiot | P, cysterna, bebniak, basetla, lutnie | P przesuwa Cysternę. 1.1 podjeżdża do jej tylnej krawędzi, 2.1 kontakt, 3.1 przechył całego P od wysiłku, 4.1 rusza `cysterna_kolo_0–3`, 5–6 Cysterna przemieszcza się o niewielki odcinek, 7.1 igła przekracza feralną plamę. | Statyczny profil, jednocześnie widoczne miejsce pchnięcia i igła | Ciemna igła na jasnym tle |
| `dalej` | 6 | przepasc | bebniak, cysterna, basetla, gitary, lutnie, P | Orkiestra kończy przerwany gest. 1–2 znajomy początek ukłonu, lecz na 2.3 igła jedzie dalej. 3.1 instrumenty osiągają pełny skłon, 4.1 Gitary rozchylają się na boki, 5.1 Basetla unosi `basetla_gitara`, 6.1 Lutnie układają się w ukośną linię. | Identyczna jak w `zaciecie` | Nasycony turkus i ciepłe drewno |
| `na_plycie` | 7 | namiot | P, bebniak, cysterna, brama | P zostaje porwany przez mechanizm. 1.1 `cysterna_ramie` unosi się, 2.1 P rusza zza Cysterny, 3–4 wznosi się po krótkim łuku na brzeg tafli, 5.1 koła osiadają na niej, 6.1 obrót tafli zabiera cały pojazd, 7.1 P odjeżdża bokiem mimo zatrzymanych kół. | Statyczna 3/4 z góry, cały tor P i obręcz bębna w kadrze | Ciepły krąg sceny, ciemna widownia |
| `solowka` | 6 | namiot | P, bebniak, cysterna, lutnie, zyrandol | P wykonuje mimowolną solówkę. 1–3 tafla obraca P o kolejne ćwierćobroty, 4.1 przejeżdża przed nieruchomą igłą, 5–6 kamera zbliża się do ciemnej plamy tafli, aż wypełnia ona obraz. | Nieruchoma podczas obrotu, następnie najazd do makro | Jak w otwarciu |
| **Suma** | **48** | | | | | |

## Paleta

| Kolor | HEX | Zastosowanie |
|---|---|---|
| Wypłowiała kość słoniowa | `#E9D3A5` | Płótno namiotu |
| Szafran | `#D99A36` | Światło sceniczne |
| Bordo | `#68252B` | Bęben i wnętrze estrady |
| Turkus | `#398C91` | Cysterna i przepaść |
| Miedź | `#AD5A32` | Instrumenty |
| Atramentowa czerń | `#211B24` | Igła i plama na tafli |

## Trzy kluczowe kadry

1. **Gramofon.** Czarna, kolczasta końcówka Cysterny dotyka mokrej tafli Bębniaka. W tle rząd instrumentów pochylonych pod tym samym kątem.
2. **Naprawa.** Po prawej Pędziwiatr całym pojazdem napiera na Cysternę, po lewej jej igła właśnie mija ciemną plamę. Oba miejsca kontaktu mieszczą się w jednym obrazie.
3. **Solista.** Pędziwiatr stoi na obracającym się bębnie zwrócony dokładnie do widza. Za chwilę, nie ruszając kołami, pokaże mu plecy.

## Ryzyka techniczne

| Ryzyko | Rozwiązanie |
|---|---|
| Widać urwane nici Bębniaka | Górna krawędź kadru na jego płaszczyźnie musi pozostać poniżej 12,5 m. Przy zmianie skali przeliczyć tę granicę proporcjonalnie. |
| Igła nie dotyka tafli | Dopasować pozycję całej Cysterny i niewielki obrót `cysterna_ramie` wokół fabrycznego przegubu. Kabinę ograniczyć do około 15–25°. |
| Ruch Cysterny przesuwa igłę w niewłaściwą stronę | Ustawić P po odpowiedniej stronie maszyny po sprawdzeniu toru końcówki w rzucie z góry. Kierunek przeskoku wynika z położenia igły względem środka tafli. |
| Zacięcie wygląda jak błąd animacji | Każdy powrót instrumentów poprzedza widoczny, szybki odskok igły. Ujęcie `dalej` powtarza dokładnie tę samą kompozycję. |
| P nie mieści się na bębnie | Dobrać skalę P tak, by długość pojazdu wynosiła około 60–65% średnicy tafli. Zachować ją przez cały film. |
| Wjazd na taflę wygląda jak przypadkowa lewitacja | To najbardziej ryzykowny ruch filmu. Ustawić początek toru na podwyższonym skraju estrady, wysokościowo blisko tafli. Pozostałą różnicę pokonać krótkim mechanicznym podskokiem z przechyłem pojazdu. |
| Obrót P wygląda jak jazda po okręgu | Po osadzeniu na tafli zatrzymać obrót kół i prowadzić cały pojazd transformacją zależną od kąta `bebniak_tafla`. |
| Pętla zdradza zmianę pozycji aktorów | Końcowe makro wyłącznie na ciemnej plamie. Zgrać kąt tafli w pierwszej i ostatniej klatce. |

**Dlaczego najtrudniejszy:** wymaga precyzyjnego zgrania dwóch istniejących modeli w jeden mechanizm oraz wiarygodnego przejścia Pędziwiatra na obracającą się powierzchnię.
