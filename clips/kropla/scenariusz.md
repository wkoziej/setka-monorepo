# „Kropla” – scenariusz

Scenariusz napisał Codex (Astra). W ujęciach mogą być drobne zmiany: obowiązuje `sceny.py`.

# 10. Kropla

## Krótka krytyka

Widz może pomyśleć, że Ryjec chce wypić wodę albo przewiercić Misę. Dlatego najpierw pokażemy rozgrzane wiertło. Dopiero potem wodę.

Samo czekanie na kroplę szybko stanie się monotonne. Wiertło będzie coraz gorętsze. Kiedy żar dotrze niemal do gogli, Ryjec straci cierpliwość.

Mała kropla może zginąć wśród detali modelu. Dostanie własne ujęcie. Powtórzymy kompozycję pierwszego obrazu dużej kropli. Ten sam kształt, refleks i drżenie.

**Pomysł filmu:** Ryjec chce pozbyć się gorąca. W zamian dostaje własną kroplę.

## 1. Historia

1. Ryjec zatrzymuje obracające się wiertło, bo jego koniec czerwienieje i zaczyna dymić.
2. Unosi łeb i dostrzega wielką kroplę pod przewieszeniem Misy.
3. Podpływa pod nią i ostrożnie podstawia rozgrzany koniec.
4. Kropla drży, lecz pozostaje na miejscu.
5. Żar zbliża się do gogli, więc Ryjec musi działać.
6. Delikatnie obraca wiertłem, a coraz silniejsze drgania kropli wreszcie ją odrywają.
7. Woda uderza w metal, para pochłania głowę, po czym Ryjec dumnie prezentuje chłodne wiertło.
8. Na jego końcu drży maleńka kopia kropli z Misy.

## 2. Mapa sceny

### Skala i ustawienie

Akcja na Grzbiecie. Wybieram prosty odcinek drogi na południe od wydmy. Bez ślimaka. Jego obecność osłabiłaby finał.

| Obiekt | Skala | Wymiary po przeskalowaniu, m |
|---|---:|---|
| Ryjec | 3,629 | 33,35 × 29,76 × 38,00 |
| Misa | 3,5 | 43,82 × 48,86 × 56,74 |

Ryjec zwrócony w stronę +X. Obrót korzenia Z o +51,34° ustawia poziomy rzut `WAY` wzdłuż +X. Wiertło zachowuje naturalny wznios około 25°.

Misa obrócona wokół Z o −120,18°. Duża kropla znajduje się na zachodnim brzegu.

### Punkty świata

Wszystkie współrzędne w metrach. Kolejność `(x, y, z)`.

| Symbol | Punkt | Położenie |
|---|---|---|
| M | Korzeń Misy | `(17, -34, -0.55)` |
| D | Zaczep dużej kropli | `(-2.84, -34, 29.41)` |
| B | Dół wiszącej kropli | `(-2.84, -34, 27.01)` |
| T | Koniec wiertła pod kroplą | `(-2.84, -34, 25.09)` |
| H | Środek łba w pozycji roboczej | `(-10.09, -34, 21.71)` |
| R | Korzeń Ryjca w pozycji roboczej | `(-18.25, -34.91, 2.11)` |
| R0 | Korzeń na początku | `(-32.25, -41.91, 0.61)` |
| R1 | Korzeń po wycofaniu | `(-25.25, -37.91, 2.11)` |
| P | Początek wyrzutu pary | `(-2.84, -34, 25.09)` |
| F | Końcówka po triumfie | `(-10.36, -37, 26.06)` |
| G | Środek drogi na wysokości akcji | `≈(-2.7, -34, 0)` |

Duża kropla ma założoną wysokość 2,40 m. Mała 0,24 m. Obie mają ten sam profil i materiał.

**Warunek montażowy:** podany fragment modelu nie zawiera geometrii końcówki wiertła. Przyjmuję roboczo odległość 8 m od H do końcówki w skali filmu. Współrzędne H, R i F wymagają kalibracji według rzeczywistego modelu.

Po zmierzeniu wektora od korzenia do końcówki `v` należy ustawić `R = T − v`. Wszystkie pozycje Ryjca i związane z nim kamery przesunąć o wynikającą różnicę. Misa pozostaje na miejscu.

### Geografia i oś

```text
                       +Y
                        ↑

          R1            │          MISA
                R ───── T          M
                       DROGA
    R0                  │
       ↗                │
──────────────────────────────────────→ +X

       KAMERY POŁUDNIOWE
```

- Ryjec pozostaje po lewej. Misa po prawej.
- Najazd Ryjca biegnie jednocześnie w prawo i w głąb kadru.
- Oś robocza przebiega wzdłuż X przy `y = -34`.
- Wszystkie kamery pozostają po południowej stronie osi.
- Kropla wisi niemal dokładnie nad środkiem drogi.
- Odległość korzeni w pozycji roboczej wynosi 35,3 m.
- Odległość H od osi Misy wynosi 27,1 m. Pod przewieszenie wchodzi przede wszystkim wiertło.

Droga ma 14 m szerokości. Ryjec zajmuje także pobocze. Po obrocie jego prostokąt ograniczający może osiągnąć około 44 m szerokości w rzucie na Y. Trzeba pozostawić wolny obszar ruchu między `x = -56` i `x = 0`, `y = -65` i `y = -12`.

Położenia drzew oraz pełnych brył nie podano. Prześwit koron, przewieszenia i kamer pozostaje do sprawdzenia na modelach. Drzewa kolidujące z przejściem należy rozsunąć. Zachować pojedyncze drzewa za Ryjcem dla skali.

## 3. Ostateczna lista ujęć

**21 ujęć · 40 taktów · 100 sekund · 2400 klatek**

Średnio 1,90 taktu na ujęcie. Pięć ujęć jednotaktowych.

Zapis `8.3` oznacza takt 8, uderzenie 3. Jedno uderzenie trwa 15 klatek. Kamera pełnoklatkowa 36 mm, obraz 16:9.

W kolumnie kamery zapisuję miejsce → cel. Wszystkie wartości w metrach. Symbol `+` przy punkcie oznacza przesunięcie w osiach świata.

| Nr | nazwa_ujecia | Takty | Akcja | Kamera |
|---:|---|---|---|---|
| 1 | `rozgrzany_metal` | 1–1 (1) | 1.1 Wirująca spirala. 1.2 Pomarańczowy żar. 1.3 Smużka dymu. 1.4 Nagłe zatrzymanie. | `(-13,-49,24)` → `(-16.84,-41,23.59)`, 85 mm. Detal, statycznie. |
| 2 | `bol_nosa` | 2–3 (2) | 2.1 Ryjec cofa łeb. 2.3 Krótko nim potrząsa. 3.1 Zastyga. 3.3 Kieruje gogle w górę i w prawo. | `(-9,-64,17)` → `(-23,-41,21)`, 40 mm. Lekki najazd na gogle. |
| 3 | `wielka_kropla` | 4–4 (1) | 4.1 Kropla na ciemnym spodzie Misy. Jasny półksiężyc odbicia. 4.3 Drobne wahnięcie. | `(-7,-50,28)` → `(-2.84,-34,28.21)`, 90 mm. Nieruchomy portret kropli. |
| 4 | `mam_pomysl` | 5–6 (2) | 5.1 Łeb wraca ku dymiącej końcówce. 5.3 Ponownie ku wodzie. 6.1 Zdecydowane wyrównanie. 6.3 Ryjec rusza. | `(-3,-63,27)` → `(-21,-41,22)`, 50 mm. Odjazd o 3 m. |
| 5 | `pod_misa` | 7–9 (3) | 7.1 Cała geografia. Misa, droga, Ryjec i jasna kropla. 7.3 Ryjec płynie w głąb. 8.3 Hamuje. 9.2 Czerwony czubek trafia pod wodę. | `(-32,-98,13)` → `(-4,-34,26)`, 20 mm. Jazda do `(-25,-94,15)`. |
| 6 | `jeszcze_nie` | 10–10 (1) | 10.1 Woda i żar w jednym obrazie. Między nimi prawie 2 m powietrza. 10.3 Dym opływa kroplę. Woda zostaje. | `(1,-49,26)` → `(-2.84,-34,26.8)`, 70 mm. Statycznie. |
| 7 | `cierpliwosc` | 11–12 (2) | 11.1 Ryjec unosi się o 45 cm. 11.3 Zatrzymanie. 12.1 Łeb odchyla się od gorąca. 12.3 Wraca. | `(-24,-62,12)` → `(-9,-34,24)`, 35 mm. Powolny obrót ku górze. |
| 8 | `falszywy_alarm` | 13–14 (2) | 13.1 Kropla wychyla się. 13.3 Wraca. 14.1 Drugie wychylenie jest mniejsze. 14.3 Zupełny bezruch. | `(-12,-47,24)` → `(-2.84,-34,28.2)`, 100 mm. Z dołu, bez ruchu. |
| 9 | `ucieka_cieplo` | 15–16 (2) | 15.1 Ryjec obniża się. 15.3 Żar wydłuża się po spirali. 16.2 Dym gęstnieje. 16.4 Łeb szarpie się w tył. | `(4,-57,20)` → `(-8,-34,23)`, 45 mm. Najazd do `(2,-54,21)`. |
| 10 | `przy_goglach` | 17–17 (1) | 17.1 Pomarańczowy refleks w goglach. 17.2 Dym przesłania jeden wizjer. 17.4 Gwałtowny odskok. | `(-3,-47,23)` → `(-10.09,-34,22)`, 85 mm. Blisko, nieruchomo. |
| 11 | `odwaga` | 18–19 (2) | 18.1 Ryjec odpływa od Misy. 18.3 Zatrzymuje się. 19.1 Patrzy na kroplę. 19.3 Wraca pod nią. | `(-37,-67,25)` → `(-9,-34,23)`, 24 mm. Krótka jazda równoległa do odwrotu. |
| 12 | `pierwszy_obrot` | 20–22 (3) | 20.1 Ćwierć obrotu. 20.3 Kropla odpowiada wahnięciem. 21.1 Stop. 21.3 Woda uspokaja się. 22.1 Pół obrotu. 22.3 Większe wahnięcie. | `(3,-52,25)` → `(-4,-34,26)`, 70 mm. Obie końcówki w kadrze. Najazd o 2 m. |
| 13 | `ani_drgnij` | 23–23 (1) | 23.1 Ryjec zastyga. 23.2 Wiertło nieruchome. 23.3 Kropla nadal się kołysze. | `(-31,-55,16)` → `(-8,-34,25)`, 40 mm. Profil z dołu. |
| 14 | `ostatnia_proba` | 24–25 (2) | 24.1 Ryjec uruchamia wolny ciągły obrót. 24.3 Dym zaczyna wirować. 25.1 Wahania wody rosną. 25.4 Kropla odchyla się skrajnie. | `(-7,-48,29)` → `(-2.84,-34,27.1)`, 75 mm. Lekki zjazd o 1 m. |
| 15 | `punkt_bez_powrotu` | 26–27 (2) | 26.1 Ryjec dostrzega wielkie wychylenie. 26.3 Zatrzymuje wiertło. 27.1 Chce się cofnąć. 27.3 Przełamuje strach i zostaje. | `(3,-62,10)` → `(-9,-34,24)`, 35 mm. Najazd do `(0,-58,12)`. |
| 16 | `zerwanie` | 28–28 (1) | 28.1 Kropla wraca do pionu. 28.2 Odrywa się. 28.3 Uderza w czubek. 28.4 Biały rozbłysk pary. | `(-5,-52,26)` → `(-2.84,-34,27)`, 80 mm. Statycznie, pełny tor spadania. |
| 17 | `wybuch_pary` | 29–31 (3) | 29.1 Obłok przesłania łeb. 29.3 Wyrzut przechodzi przez koronę drzewa. 30.1 Ryjec odruchowo odskakuje. 30.3 Para osiąga największy rozmiar. 31.2 Zaczyna się rozrywać. | `(-26,-88,7)` → `(-4,-34,25)`, 18 mm. Szybki odjazd o 8 m na wyrzucie. |
| 18 | `czy_przezyl` | 32–33 (2) | 32.1 W bieli widać tylko gogle. 32.3 Łeb opada. 33.1 Ryjec próbuje poruszyć wiertłem. 33.3 Krótki, swobodny obrót. | `(-1,-58,25)` → `(-14,-36,22)`, 70 mm. Delikatny najazd. |
| 19 | `zimny_nos` | 34–36 (3) | 34.1 Ryjec wysuwa się z pary. 34.3 Po raz pierwszy widać całe ciemne wiertło. 35.1 Sprawdza je obrotem. 35.3 Unosi dumnie łeb. 36.1–36.4 Trzyma zwycięską pozę. | `(-36,-69,9)` → `(-16,-37,23)`, 35 mm. Łuk do `(-29,-68,12)`. |
| 20 | `cos_zostalo` | 37–38 (2) | 37.1 Z końca spirali znika ostatnia para. 37.3 Błyska mały refleks. 38.1 Ryjec przerywa triumf. 38.3 Minimalnie pochyla łeb. | `(-5,-49,27)` → F, 85 mm. Najazd o 4 m. Końcówka na tle nieba. |
| 21 | `moja_kropla` | 39–40 (2) | 39.1 Maleńka kropla wypełnia kadr. 39.3 Powtarza wahnięcie z ujęcia 3. 40.1 Zastyga. 40.3 Jeszcze jedno mikroskopijne drgnięcie. Cięcie do czerni. | `F+(-0.42,-1.60,-0.14)` → `F+(0,0,-0.12)`, 90 mm. Identyczna kompozycja jak w ujęciu 3. |

Pierwsze 25 sekund zamyka ujęcie 6. Widz zna problem, rozwiązanie i przeszkodę. Widzi również dokładną odległość między wodą a metalem.

## 4. Ścieżki ruchu

Klucze podaję w taktach i uderzeniach. Klatka początkowa to 1.

`klatka = 1 + 60 × (takt − 1) + 15 × (uderzenie − 1)`

Pozycje w metrach. Kąty w stopniach. Obroty łba i tułowia są przyrostami względem pozycji roboczej. Dodatni wznios kieruje czubek w górę.

### `ryjec` — przemieszczanie całej postaci

| Klucz | Pozycja |
|---|---|
| 1.1 | R0 |
| 6.3 | R0 |
| 7.3 | `(-28,-39,1.1)` |
| 8.3 | `(-20,-35.5,2.0)` |
| 9.2 | R |
| 11.3 | `R+(0,0,0.45)` |
| 15.1 | R |
| 17.4 | R |
| 18.2 | `R+(-2.5,-1,-0.4)` |
| 19.1 | `R+(-2.5,-1,-0.4)` |
| 20.1 | R |
| 27.1 | `R+(-0.25,0,0)` |
| 27.3 | R |
| 30.1 | R |
| 30.4 | `R+(-3,-1,-0.8)` |
| 33.3 | `R+(-3,-1,-0.8)` |
| 34.4 | R1 |

Łagodne przyspieszanie i zdecydowane hamowanie. Bez kołysania w bezruchu.

### `ryjec_tulow` — wznios

`1.1 → 0° · 2.2 → −3° · 3.1 → 0° · 6.1 → +2° · 9.2 → 0°`

`17.4 → −3° · 19.3 → 0° · 30.3 → −6° · 32.3 → −4° · 34.3 → 0° · 35.3 → +3° · 38.3 → +2°`

### `ryjec_leb` — wznios i skręt

Wartości `(wznios, skręt)`. Skręt dodatni w stronę +Y.

| Klucz | Kąty |
|---|---|
| 1.1 | `(0,0)` |
| 2.1 | `(-7,0)` |
| 2.3 / 2.4 | `(-4,+5)` / `(-4,-5)` |
| 3.1 | `(0,0)` |
| 3.3 | `(+9,+13)` |
| 5.1 | `(-6,0)` |
| 5.3 | `(+9,+13)` |
| 6.1 | `(0,+13)` |
| 9.2 | `(0,0)` |
| 12.1 / 12.3 | `(-3,0)` / `(0,0)` |
| 16.4 | `(-4,0)` |
| 17.4 | `(-8,-4)` |
| 19.1 | `(+7,+4)` |
| 20.1 | `(0,0)` |
| 26.1 | `(+2,0)` |
| 26.3 | `(0,0)` |
| 30.3 | `(-7,-4)` |
| 32.3 | `(-5,0)` |
| 34.3 | `(0,0)` |
| 35.3 | `(+5,0)` |
| 38.3 | `(+3,0)` |

W ujęciach 20–21 cel kamery podąża za rzeczywistym końcem wiertła. Korekta łba nie może wyrzucić kropli z kadru.

### `ryjec_wiertlo` — obrót lokalny X

Kąt narastający. Interpolacja liniowa podczas obrotu.

| Klucz | Kąt |
|---|---:|
| 1.1 | 0° |
| 1.3 | 540° |
| 1.4 | 630° |
| 20.1 | 630° |
| 20.2 | 720° |
| 22.1 | 720° |
| 22.3 | 900° |
| 24.1 | 900° |
| 25.1 | 1260° |
| 26.3 | 1800° |
| 33.1 | 1800° |
| 33.3 | 1890° |
| 35.1 | 1890° |
| 35.3 | 2250° |

Od 35.3 pełne zatrzymanie. Mała kropla może spokojnie pozostać na końcu.

### `misa_kropla` — wahnięcie i spadanie

Obrót wokół zaczepu D. Wahnięcie w płaszczyźnie XZ. Bez rozciągania geometrii.

`4.1 → 0° · 4.3 → +3° · 4.4 → 0°`

`13.1 → +7° · 13.3 → −5° · 14.1 → +3° · 14.3 → 0°`

`20.3 → +6° · 21.1 → −4° · 21.3 → 0°`

`22.3 → +10° · 23.1 → −8° · 23.3 → +5°`

`24.1 → −6° · 24.3 → +12° · 25.1 → −17° · 25.4 → +22° · 28.1 → 0°`

Między 25.4 a 28.1 jeszcze dwa gasnące wychylenia. Ostatnie przejście przez pion kończy się zerwaniem.

- **28.2** — odłączenie od D.
- **28.3** — przesunięcie Z o −1,92 m. Kontakt z T.
- **28.4** — ukrycie dużej kropli wewnątrz pary.

Spadek przyspieszony zgodnie z grawitacją. Pokonanie 1,92 m trwa około 15 klatek.

### `ryjec_iskra` — żar

Iskra pozostaje związana z osią wiertła. Odległość liczona od czubka w stronę gogli.

`1.1 → 0,3 m · 15.1 → 0,5 m · 16.2 → 3 m · 17.1 → 5 m · 20.1 → 3 m · 26.1 → 4 m · 28.3 → wygaszenie`

### Efekty potrzebne do filmu

Dym, para, zmiana emisji metalu i mała kropla są dodatkowymi efektami. Nie wymagają nowych przegubów postaci.

| Efekt | Klucze |
|---|---|
| Żar metalu | 1.1 pomarańczowy czubek → 15.3 połowa spirali → 17.1 niemal cała spirala → 28.3 wygaszenie |
| Dym | 1.2 cienka smuga → 16.2 gęsty → 17.2 przy goglach → 24.3 wirujący → 28.3 koniec |
| Para | 28.3 promień 0,3 m → 28.4 4 m → 29.3 13 m → 30.3 20 m → 33.1 rozproszenie → 37.1 ostatnie pasma |
| Mała kropla | Kopia `misa_kropla` w skali 0,1. Zaczepiona pod czubkiem od 28.4. Odsłonięta w 37.3 |
| Wahnięcie małej kropli | 39.1 0° → 39.3 +3° → 39.4 0° → 40.3 −1,5° → 40.4 0° |
| `swiat_grzbiet_liscie` | 29.1 0° → 29.3 odgięcie 12° od P → 30.2 −4° → 31.2 0° |

`misa_maszty`, `misa_iglice` i `misa_krople` pozostają nieruchome. Widz powinien śledzić jedną konkretną kroplę.

## 5. Trzy największe ryzyka

| Ryzyko | Sprawdzenie na animatiku |
|---|---|
| **Widz nie rozumie, po co Ryjec podpływa.** | Pokazać pierwsze 25 sekund bez muzyki. Zapytać, czego chce Ryjec i dlaczego jeszcze tego nie dostał. Jeśli odpowiedź brzmi „chce wiercić”, wzmocnić dym i wydłużyć zatrzymanie w ujęciu 6 kosztem najazdu. |
| **Wiertło nie dosięga kropli albo głowa przecina Misę.** | Zmierzyć rzeczywistą końcówkę. Obejrzeć takty 9–28 z góry i z boku. Sprawdzić również pień, korony, drogę oraz wszystkie kamery. Wymagać 1 m luzu od skały poza miejscem kontaktu z wodą. |
| **Puenta wygląda jak przypadkowa plamka.** | Zestawić klatki z ujęć 3 i 21. Obrys, kierunek światła, refleks i wielkość kropli w obrazie powinny się pokrywać. Następnie pokazać cały finał w pomniejszeniu. Widz powinien rozpoznać powrót pierwszej kropli bez dodatkowego wyjaśnienia. |

**Ostatni obraz:** na początku ogromna Misa miała pod sobą jedną niesforną kroplę. Teraz ma ją Ryjec. Przez ostatnie dwie sekundy nic nie powinno konkurować z tym odkryciem.
