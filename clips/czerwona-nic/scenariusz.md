# „Czerwona nić” – scenariusz

Scenariusz napisał Codex (Astra). W ujęciach mogą być drobne zmiany: obowiązuje `sceny.py`.

## Krótka krytyka

Największy problem to powód powrotu. Widz może uznać, że jeździec wraca po zgubioną rzecz. Dlatego koniec nici po uwolnieniu wraca do niego. Jeździec ma już wszystko. Dopiero wtedy dostrzega pustą dłoń Kolosa.

Drugi problem to czytelność szpuli. Sam obrót czerwonego walca będzie niemal niewidoczny. Szpula dostaje biały znak na tarczy i jasny rdzeń. W miarę rozwijania czerwieni ubywa.

Trzeci problem to skala. Nić musi być widoczna również między całymi olbrzymami. Przyjmuję średnicę 14 cm. Na tle turkusowej mgły będzie wyglądała jak cienka czerwona kreska.

**Najważniejszy obraz filmu:** dwa razy widzimy tę samą dłoń pod nicią. Za pierwszym razem nić trafia tam przypadkiem. Za drugim jeździec świadomie ją opuszcza.

# 12. Czerwona nić

**21 ujęć · 42 takty · 105 sekund · 2520 klatek**

## 1. Historia

1. Nosiciel niesie przez Aleję jeźdźca ze szpulą czerwonej nici na ramieniu.
2. Luźny koniec zahacza o opuszczoną dłoń nieruchomego Kolosa.
3. Nosiciel maszeruje dalej, więc szpula zaczyna wirować.
4. Jeździec próbuje ją zatrzymać, lecz odsłania się już jasny rdzeń i ostatni zwój gwałtownie się napina.
5. Kolos unosi dłoń i pozwala nici się zsunąć, przez co uwolniony koniec wraca do jeźdźca.
6. Uradowany jeździec prostuje się, ale zauważa, że Kolos nadal trzyma pustą dłoń w niewygodnej pozycji.
7. Zatrzymuje Nosiciela, wraca do Kolosa i sam opuszcza nić na jego dłoń.
8. Nosiciel ponownie odchodzi, a jeździec spokojnie pozwala szpuli się obracać.

## 2. Mapa sceny

### Układ świata

Droga biegnie wzdłuż Y. Nosiciel idzie w kierunku −Y. Kolos stoi po zachodniej stronie drogi, przy −X. Obaj początkowo patrzą w −Y.

Akcję umieszczam na południowym przedłużeniu Alei. Tutaj można zachować skalę modeli bez wciskania ich między korony drzew.

| Element | Pozycja (x, y, z) w metrach |
|---|---|
| Kolos, podstawa | (−33, −28, 0) |
| Kolos, wysokość | 45 |
| Nosiciel, początek | (0, −33, 0) |
| Nosiciel, zaczepienie | (0, −36, 0) |
| Nosiciel, największe oddalenie | (0, −57, 0) |
| Nosiciel, powrót | (0, −36, 0) |
| Nosiciel, finał | (0, −51, 0) |
| Jeździec, środek sylwetki | (0, Y−1, 31) |
| Szpula na ramieniu jeźdźca | (−3, Y−2, 31) |
| Dłoń Kolosa, zaczepienie A | (−10, −39, 27) |
| Dłoń Kolosa, uwolnienie B | (−10, −39, 30) |
| Dłoń Kolosa, przyjęcie C | (−8, −39, 30) |
| Wolny koniec przy szpuli | (−4, Y−2, 29) |
| Słup światła | istniejący, w głębi +Y |

Y oznacza aktualną pozycję Nosiciela. Współrzędne dłoni i ramienia są celami inscenizacyjnymi. Trzeba je dopasować do rzeczywistych przegubów.

### Skala i prześwity

| Model | Mnożnik | Szerokość | Głębokość |
|---|---:|---:|---:|
| Nosiciel | 4,126 | 25,75 m | 18,11 m |
| Kolos | 6,276 | 38,22 m | 26,80 m |

Obwiednia Nosiciela sięga do x = −12,88. Obwiednia Kolosa do x = −13,89. Zostaje około **1 m między obwiedniami spoczynkowymi**. To mało. Tylko pracująca ręka Kolosa wchodzi nad bok Nosiciela.

Najbliższe podane drzewo stoi przy (−26, 4). Północna krawędź Kolosa kończy się przy y = −14,6. Pozostaje 18,6 m do podstawy drzewa.

Potrzebny jest wolny pas dla Nosiciela o szerokości co najmniej 26 m, z dodatkowym miejscem na wychylenia nóg. Szerokości płyt i południowego zasięgu drogi nie podano. Należy sprawdzić, czy potrzebne będzie przedłużenie nawierzchni.

### Kamera i oś

```text
                    +Y
             słup i drzewa

       KOLOS          droga
       −33,−28          │
            dłoń ─── NOSICIEL
                     0,−36
                       │
                       ↓
                     0,−57

  kamery zachodnie  ↗  ↑
                 kamery południowe
                    −Y
```

Kamery pozostają po stronie −X, przeważnie również po stronie −Y względem akcji. Marsz w planach bocznych biegnie w prawo. Powrót biegnie w lewo.

Nosiciel wraca tyłem. Nie wykonuje obrotu szerokiego na kilkadziesiąt metrów. Jeździec kieruje powrotem przez wychylenie całej sylwetki.

Ślimaka w tym filmie nie ma.

### Rekwizyt

- Szpula o średnicy 2,4 m i szerokości 1,4 m.
- Oś obrotu wzdłuż X. Biała kreska na zewnętrznej tarczy.
- Jasny rdzeń o średnicy 0,9 m.
- Czerwony nawój zmienia promień.
- Nić jako krzywa Béziera. Pięć punktów kontrolnych.
- Wolny odcinek na początku ma około 8 m. Leży na zewnętrznej krawędzi pancerza i zwisa.
- Po uwolnieniu nić sprężyście wraca. Ten sam efekt pokazujemy wcześniej w miniaturze.

## 3. Lista ujęć

Zapis `6.3` oznacza takt 6, uderzenie 3. Współrzędne kamery podaję w metrach. `S` oznacza środek szpuli, `J` jeźdźca. A, B i C odpowiadają mapie.

| Nr | nazwa_ujecia | Takty | Akcja | Kamera, cel, ogniskowa, ruch |
|---:|---|---|---|---|
| 1 | aleja | 1–3 (3) | 1.1 Kolos stoi. 1.3 Nosiciel wchodzi między niego i oś drogi. 2.3 Widać czerwony ogon nici. 3.3 Ogon zbliża się do dłoni. | (−58,−97,19) → (−13,−31,22), 24 mm. Powolny najazd 5 m. Cała geografia. |
| 2 | luzny_koniec | 4 (1) | 4.1 Koniec podskakuje na krawędzi pancerza. 4.3 Zsuwa się na dłoń. | (−17,−49,31) → A, 85 mm. Bez ruchu. |
| 3 | zaczep | 5–6 (2) | 5.1 Dłoń pozostaje nieruchoma. 5.3 Nosiciel odchodzi. 6.1 Luźny łuk prostuje się. 6.3 Nić ciągnie szpulę. | (−27,−58,33) → (−7,−40,29), 40 mm. Panorama od dłoni do szpuli. |
| 4 | pierwszy_obrot | 7 (1) | 7.1 Biała kreska rusza. 7.3 Wykonuje pierwszy szybki obrót. | (−12,−47,35) → S, 100 mm. Jazda z Nosicielem. |
| 5 | skad_ciagnie | 8–9 (2) | 8.1 Jeździec przechyla się ku szpuli. 8.3 Odchyla całe ciało ku tyłowi. 9.2 Za jego ramieniem widać Kolosa i nić. | (−15,−60,38) → J, 50 mm. Odjazd odsłania dłoń. |
| 6 | hamulec | 10 (1) | 10.1 Jeździec opuszcza rękę na tarczę. 10.2 Szpula staje. 10.3 Nić napina się. 10.4 Ręka odskakuje. | (−10,−51,34) → S, 85 mm. Krótki przechył za ręką. |
| 7 | coraz_dalej | 11–12 (2) | 11.1 Nosiciel przyspiesza. 11.3 Kolos pozostaje zakotwiczony. 12.2 Czerwona przekątna rośnie w głąb kadru. | (−41,−78,12) → (−10,−43,24), 24 mm. Jazda 6 m ku drodze. |
| 8 | bialy_rdzen | 13–14 (2) | 13.1 Nawój wyraźnie maleje. 13.3 Pojawia się jasny rdzeń. 14.2 Jeździec dociska drugą rękę. 14.4 Obie ręce zostają odepchnięte. | (−12,−60,36) → S, 85 mm. Kamera podąża za szpulą. |
| 9 | proba_sprezyny | 15 (1) | 15.1 Dłoń Kolosa ustępuje o metr. 15.2 Nić tworzy łuk. 15.3 Łuk gwałtownie znika. Dłoń wraca. | (−22,−53,24) → A, 50 mm. Statycznie. |
| 10 | ostatni_zwoj | 16–17 (2) | 16.1 Na jasnym rdzeniu pozostaje jeden czerwony zwój. 16.3 Kreska nagle staje. 17.1 Szarpnięcie zgina jeźdźca nad krawędzią. 17.3 Ręce zawisają nad pustką. | (−13,−66,37) → S, 70 mm. Szybka panorama na J. |
| 11 | napiecie | 18–19 (2) | 18.1 Nosiciel kończy krok. 18.3 Nić jest idealnie prosta. 19.1 Ciało jeźdźca drży. 19.3 Kolos zaczyna podnosić przedramię. | (−40,−83,36) → (−10,−47,27), 35 mm. Powolny najazd. |
| 12 | otwarta_dlon | 20–21 (2) | 20.1 Dłoń unosi się. 20.3 Obraca grzbietem w dół i przechyla ku końcom palców. 21.2 Nić przesuwa się ku krawędzi. 21.4 Zsuwa się. | (−19,−50,34) → B, 85 mm. Tilt za dłonią. |
| 13 | uwolnienie | 22 (1) | 22.1 Czerwona linia zapada się w łuk. 22.2 Koniec przelatuje ku Nosicielowi. 22.4 Szpula obraca się wstecz. | (−27,−72,37) → (−6,−49,29), 40 mm. Szybka panorama wzdłuż nici. |
| 14 | odzyskana_nic | 23–24 (2) | 23.1 Koniec zatrzymuje się przy ramieniu. 23.3 Jeździec prostuje się. 24.1 Unosi obie ręce. 24.3 Nosiciel podnosi pudło o 1,65 m. Krótki triumf. | (−11,−69,34) → J, 70 mm. Kamera zostaje nisko względem podnoszonej postaci. |
| 15 | pusta_dlon | 25–27 (3) | 25.1 Jeździec opuszcza ręce. 25.3 Odchyla się ku tyłowi. 26.1 W głębi pusta dłoń. 26.3 Kolos nadal ją trzyma. 27.3 Jeździec nieruchomieje. | (−16,−72,39) → J, 35 mm. Zmiana ostrości na B. |
| 16 | spojrzenie_kolosa | 28–29 (2) | 28.1 Dłoń pozostaje wyciągnięta. 28.3 Zaczyna powoli opadać. 29.2 Zatrzymuje się wpół drogi. | (−22,−55,30) → B, 85 mm. Nieruchomo. Samotna dłoń na tle mgły. |
| 17 | zawroc | 30–31 (2) | 30.1 Jeździec przyciąga rękę do szpuli. 30.3 Drugą kieruje ku Kolosowi. 31.1 Nosiciel obniża pudło. 31.3 Pierwsza stopa idzie wstecz. | (−32,−76,18) → (−2,−55,20), 35 mm. Odjazd odsłania nogi. |
| 18 | powrot | 32–35 (4) | 32.1 Szybki marsz tyłem. 33.1 Jeździec wychylony ku Kolosowi. 34.1 Dłoń Kolosa zatrzymuje opadanie i wraca w górę. 35.3 Ostatni krok. | (−54,−81,23) → (−14,−40,22), 24 mm. Jazda równoległa 12 m w +Y. |
| 19 | podanie | 36–38 (3) | 36.1 Kolos podstawia dłoń. 36.3 Jeździec pochyla całe ciało. 37.1 Obraca szpulę ręką. 37.3 Czerwony koniec opada. 38.2 Spoczywa na dłoni. 38.4 Bezruch. | (−17,−49,35) → C, 70 mm. Powolny zjazd od ramienia ku dłoni. |
| 20 | pozwolenie | 39–40 (2) | 39.1 Nosiciel rusza. 39.3 Szpula zaczyna się obracać. 40.1 Ręka jeźdźca zbliża się jak w ujęciu 6. 40.3 Zatrzymuje się i spokojnie odsuwa. | (−14,−53,36) → S, 85 mm. Jazda z pojazdem. |
| 21 | czerwona_nic | 41–42 (2) | 41.1 Dwie oddalające się sylwetki łączy nić. 41.3 Kolos podtrzymuje ją dłonią. 42.1 Nosiciel zwalnia. 42.3 Zostaje lekki, spokojny zwis. | (−65,−108,42) → (−15,−40,23), 35 mm. Delikatny odjazd. Cięcie na czerwonej linii. |

Do końca taktu 10 widz zna przyczynę, cel jeźdźca i przeszkodę. Upływa dokładnie 25 sekund.

## 4. Ścieżki ruchu

Klatka = `1 + 60 × (takt − 1) + 15 × (uderzenie − 1)`.

Wartości kątowe są przyrostami względem pozycji spoczynkowej. Kierunki opisuję względem postaci. Dokładne osie lokalne wynikają z modelu.

### Nosiciel

**Cały model, Y w metrach**

`1.1 → −33; 4.1 → −36; 7.1 → −38; 10.1 → −41; 13.1 → −46; 16.1 → −52; 18.1 → −55; 25.1 → −56; 30.3 → −57; 31.3 → −57; 33.1 → −49; 35.3 → −36; 38.4 → −36; 41.1 → −46; 42.3 → −51`

Od taktu 18 Nosiciel niemal stoi pod napięciem. Po uwolnieniu robi jeszcze jeden mały krok. Jeździec zatrzymuje go przed powrotem.

**Pudło, wysokość względem pełnego wyprostu**

`1.1 → −1,65 m; 17.1 → −1,85; 23.3 → −1,65; 24.3 → 0; 30.3 → 0; 31.1 → −1,65; 35.3 → −1,65; 36.3 → −0,6; 38.4 → −1,65`

**Nogi 0, 1, 2 wraz z kolanami i stopami**

Kąty wszystkich dziewięciu części wylicza `przegub.py`.

- Kolejność podpór podczas marszu `0 → 2 → 1`. Przy powrocie odwrotna.
- Cykl zwykły trwa 4 uderzenia. Szybki powrót wymaga skrócenia cyklu do około 2,5 uderzenia.
- Stopa względem biodra podczas zwykłego kroku od −1,45 do +2,15 m w kierunku jazdy. Uniesienie 1,15 m.
- Przy cofaniu od +2,15 do −1,45 m. Uniesienie 1,45 m.
- `18.1` wygaszenie chodu. `25.1–30.3` pojedyncze dostawienie. `31.3` start cofania. `35.3` pełne podparcie. `39.1` ponowny marsz.
- Podczas podporu stopa pozostaje nieruchoma w świecie. Czas cyklu dopasować do przesunięcia korpusu.

**`nosiciel_jezdziec` — pochylenie całej postaci**

`1.1 → 0°; 8.1 → 18° ku szpuli; 8.3 → 22° ku tyłowi; 10.1 → 28° ku szpuli; 10.4 → 8°; 14.2 → 32°; 17.1 → 38°; 19.1–19.4 → 38° ±2°; 22.2 → 12°; 23.3 → 0°; 24.1 → 10° w tył; 25.3 → 25° ku Kolosowi; 30.3 → 30° ku Kolosowi; 36.3 → 35° ku dłoni; 38.2 → 15°; 40.3 → 0°`

**Ręka po stronie szpuli**

`1.1 → spoczynek; 10.1 → tarcza; 10.4 → odrzut 35°; 14.2 → tarcza; 14.4 → odrzut 45°; 17.1 → wyciągnięta; 24.1 → w górę 65°; 25.1 → w dół; 30.1 → szpula; 37.1 → obrót przy tarczy 30°; 38.2 → bezruch; 40.1 → nad tarczę; 40.3 → spoczynek`

**Druga ręka**

`8.3 → w tył 25°; 14.2 → ku szpuli; 14.4 → odrzut 40°; 17.1 → wyciągnięta; 24.1 → w górę 65°; 25.1 → opuszczona; 30.3 → wskazuje Kolosa; 35.3 → opuszczona; 36.3 → ku dłoni; 38.4 → spoczynek`

Ręce obracają się wyłącznie w barkach. Bez ruchu nadgarstków i palców. `nosiciel_kabel` pozostaje bez własnej animacji.

### Kolos

Pracuje ręka po stronie +X świata. Przyjmuję dla niej sufiks `_l`, zgodnie z kierunkiem patrzenia w −Y.

**`kolos_ramie_l`, `kolos_przedramie_l` — wspólny cel końca łańcucha**

`1.1 → A; 15.1 → (−9,−39,27); 15.3 → A; 19.3 → początek uniesienia; 20.3 → B; 28.1 → B; 29.2 → (−10,−39,28); 34.1 → B; 36.1 → C; 38.2 → C; 41.3 → (−9,−39,29)`

Najpierw obraca się przedramię. Ramię dołącza dopiero przy podaniu. Cele rozwiązać obrotem obu istniejących części.

**`kolos_dlon_l` — nachylenie powierzchni dłoni**

`1.1 → 12° ku wnętrzu; 20.1 → 0°; 21.2 → 35° ku końcom palców; 21.4 → 45°; 22.3 → 0°; 29.2 → −15°; 36.1 → 0°; 38.2 → 12° ku wnętrzu; 42.3 → 12°`

Tułów, druga ręka i obie nogi pozostają nieruchome. Pięść podporowa cały czas stoi na ziemi. Tylna noga pozostaje złożona.

### Szpula i nić

**Szpula — prędkość w obrotach na sekundę**

`1.1 → 0; 6.3 → 0,25; 7.3 → 0,8; 10.2 → 0; 10.4 → 1,2; 13.3 → 1,8; 14.2 → 0,2; 14.4 → 2,2; 16.3 → 0; 22.2 → −2,4; 23.1 → 0; 37.1 → 0,35; 38.2 → 0; 39.3 → 0,45; 42.3 → 0`

To prędkości wizualne. Kąt otrzymujemy przez całkowanie. Przy maksymalnej prędkości biały znak przesuwa się o 33° na klatkę.

**Promień czerwonego nawoju**

`1.1 → 1,20 m; 8.1 → 1,02; 13.1 → 0,70; 16.1 → 0,49; 16.3 → 0,46; 23.1 → 1,15; 38.2 → 1,02; 42.3 → 0,72`

**Krzywa nici**

P0 przy szpuli. P1 na zewnętrznej krawędzi pancerza. P2 steruje zwisem. P3 prowadzi nić nad dłonią. P4 jest wolnym końcem.

| Klucz | P4 i kształt krzywej |
|---|---|
| 1.1 | Zwisa z pancerza. Kołysanie 0,4 m. |
| 4.3 | A. Koniec leży przez dłoń. |
| 6.1 | Zwis 0,5 m. |
| 10.3 | Zwis 0,05 m. |
| 15.2 | Zwis 1,2 m. |
| 15.3 | Zwis 0,1 m. |
| 16.3–20.1 | Prosta napięta linia. |
| 21.2 | P4 przesuwa się po powierzchni dłoni ku palcom. |
| 21.4 | P4 odrywa się od dłoni. |
| 22.1 | Zwis 3 m. |
| 22.2 | P4 w połowie drogi do szpuli. |
| 23.1 | P4 przy ramieniu. |
| 37.3 | P4 opada nad C. |
| 38.2 | P4 leży na C. P3 przechodzi przez krawędź dłoni. |
| 39.3 | Zwis 0,8 m. |
| 42.3 | Zwis 1,4 m. |

Sprężysty powrót i zmiana grubości nawoju są umowne. Priorytetem jest czytelność ruchu. Bez symulacji i bez animacji pojedynczych palców.

## 5. Trzy największe ryzyka

| Ryzyko | Próba na animatiku |
|---|---|
| **Widz sądzi, że jeździec wraca po nić.** | Pokazać film bez tytułu. Zatrzymać po ujęciu 16. Zapytać, gdzie jest koniec nici i dlaczego jeździec patrzy za siebie. Musi być jasne, że nić już odzyskał. |
| **Dłoń nie dosięga miejsca podania albo przenika pancerz.** | Najpierw ustawić pozy z 4.3, 21.4 i 38.2. Sprawdzić je z góry i z boku na pełnych modelach. Potem sprawdzić cały powrót, podpory nóg, skrajne wychylenia i pozycje kamer. |
| **Obrót szpuli i zagrożenie giną w skali.** | Obejrzeć pierwsze 45 sekund w rozdzielczości 640 × 360, bez dźwięku. Widz powinien rozpoznać zaczepienie, próbę hamowania i ostatni zwój. W finale czerwona linia powinna mieć co najmniej 2 piksele. W razie potrzeby zwiększyć jej grubość ekranową. |

**Najważniejsze cięcie filmu to przejście z ujęcia 19 do 20.** Widz spodziewa się kolejnej walki ze szpulą. Jeździec cofa rękę. Dopiero ten gest potwierdza, że tym razem naprawdę chce, żeby nić się rozwijała.

Wymiary obwiedni policzyłem z podanych danych. Zasięg ramion, prześwity kamer i wykonalność szybkiego cofania pozostają do sprawdzenia na modelach. Zgodnie z poleceniem nie czytałem plików.
