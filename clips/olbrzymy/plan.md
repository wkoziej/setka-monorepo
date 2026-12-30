# Olbrzymy: plan 13 filmów

Scenariusze i reguły napisał Codex (Astra). Poprawki z tej części mają pierwszeństwo przed resztą pliku.

## Poprawki po sprawdzeniu modeli

- **Nr 1.** `kolos` stoi na jednej nodze, która kończy się pięścią. Gdy ją podniesie, nie ma na czym stać. Film wymaga rozłożenia drugiej nogi (`kolos_noga_tyl`).
- **Nr 2.** Nogi `miotlarz` są sztywne od biodra. Film wymaga miotły, która się ugina, albo kolan.
- **Nr 3.** Nogi `bebniak` są sztywne od biodra. Obniżenie ciała wymaga kolan.
- **Nr 4.** Zmiana historii: Ryjec wierci i widzi, że trąba też się kręci. Zatrzymuje wiertło i trąba staje. Rusza i trąba rusza. Ryjec jest pewny, że to on nią kręci. Odchodzi dumny, a trąba kręci się dalej bez niego. Finał to daleki plan: Ryjec jest małym punktem przy ogromnym leju.
- **Nr 5.** `nosiciel` ma kolano tylko w jednej z trzech nóg. Wyprost wymaga kolan we wszystkich nogach.
- **Nr 6 i 13.** Czaszka ma w obu filmach tę samą wysokość: 140 m. Najpierw trzeba sprawdzić, czy ruch oka widać z drogi i czy między zębami jest otwór.
- **Nr 10.** `misa_krople` to jedna część. Drżenie jednej kropli wymaga osobnej kropli.
- `blaszak` nie ma ruchomych nóg. W filmach 9 i 11 stoi w miejscu.
- Skala: gdy ślimak jest duży na pierwszym planie, olbrzym traci wielkość. Ślimak ma stać blisko olbrzyma, a nie blisko kamery.

### A. Montaż i dynamika

**Tak. Przeszedłbym z 8 do 18 ujęć na film. Najpierw animatik całych dwóch minut, potem produkcja poszczególnych ujęć.**

Obecny problem widzę przede wszystkim w powtarzalności informacji wizualnej. Zmieniają się dekoracje, ale widz wciąż obserwuje podobnej wielkości postacie z podobnej odległości, jadące w podobnym kierunku.

#### Proponowany rytm filmu

| Długość ujęcia | Taktów | Klatek | Liczba | Razem |
|---|---:|---:|---:|---:|
| 2,5 s | 1 | 60 | 4 | 10 s |
| 5 s | 2 | 120 | 5 | 25 s |
| 7,5 s | 3 | 180 | 4 | 30 s |
| 10 s | 4 | 240 | 4 | 40 s |
| 15 s | 6 | 360 | 1 | 15 s |
| **Łącznie** | **48** | **2880** | **18** | **120 s** |

Przykładowa konstrukcja dramaturgiczna:

| Czas | Funkcja | Ujęcia |
|---|---|---|
| 0–20 s | Intrygujący detal, przedstawienie miejsca i celu | 5 + 7,5 + 7,5 |
| 20–45 s | Pojawienie się przeszkody | 10 + 5 + 10 |
| 45–75 s | Próby i narastanie napięcia | 5 + 2,5 + 7,5 + 2,5 + 5 + 7,5 |
| 75–95 s | Decyzja i kulminacja | 2,5 + 5 + 2,5 + 10 |
| 95–120 s | Wielkie odkrycie i powrót do pętli | 15 + 10 |

Najkrótsze ujęcia służą do pokazania przyczyny, reakcji, kontaktu i konsekwencji. Najdłuższe zostawiłbym dla monumentalnego ruchu kamery, który zmienia rozumienie całej sceny.

**Olbrzymy mogą poruszać się bardzo wolno, a film może być dynamiczny.** Wystarczy zestawić nieruchomy detal podnoszącej się stopy, szybki przejazd pod nią i bardzo szeroki plan jej lądowania.

#### Jak produkować

1. Rozpisać 18 ujęć jako miniatury z zaznaczoną osią ruchu.
2. Zbudować jeden wspólny układ przestrzenny świata i postaci.
3. Zrobić animatik w Workbench, 640 × 360, 24 kl/s, z uproszczonymi pozami.
4. Obejrzeć bez muzyki. Sprawdzić, czy wiadomo, czego chce bohater.
5. Dopiero wtedy dopracować animację, światło i renderować ujęcia osobno.

Największe ryzyka to przeskoki pozycji między ujęciami, utrata orientacji na drodze, mechaniczne cięcie co takt i zbyt szybkie pokazywanie olbrzymów. Szczególnie pilnowałbym ciągłości ich gestów. Jeden krok Piechura może trwać przez trzy kolejne ujęcia.

---

### B. Dziesięć reguł operatorskich serii

| # | Reguła | Test |
|---|---|---|
| 1 | Droga prowadzi widza. | W minimum 60% ujęć z przemieszczaniem dominuje ruch po osi Y. |
| 2 | Zachowujemy kierunek podróży. | Przekroczenie osi 180° wymaga wcześniejszego kadru osiowego albo widocznego przejazdu kamery przez oś. |
| 3 | Każdy film ma trzy rodziny ogniskowych. | 18–24 mm do skali, 35–50 mm do gestów, 70–100 mm do kompresji odległości. |
| 4 | Zmieniamy wielkość planu. | W minimum 10 z 17 cięć wysokość głównego obiektu w kadrze zmienia się przynajmniej dwukrotnie. |
| 5 | Olbrzym dostaje własny punkt widzenia. | Minimum jedno ujęcie z wysokości 25–50 m i jedno poniżej 2 m. |
| 6 | Skala wymaga wspólnego gruntu. | Przynajmniej raz widzimy jednocześnie podstawy obu porównywanych postaci, stojących w zbliżonej głębokości. |
| 7 | Monument odsłaniamy stopniowo. | Przed pierwszym pełnym planem olbrzyma pokazujemy minimum dwa fragmenty jego sylwetki. |
| 8 | Kamera porusza się przestrzennie. | Minimum dwa przejazdy z wyraźną paralaksą pierwszego planu, np. między pniem a nogą. |
| 9 | Gest ma ciężar. | Przygotowanie ruchu trwa minimum 12 klatek, przeniesienie ciężaru olbrzyma minimum 60 klatek, po kontakcie zostaje minimum 12 klatek na reakcję. |
| 10 | Puenta musi być czytelna w bezruchu. | Zatrzymana klatka finałowa wyjaśnia odkrycie, a ostatnie 2,5 s prowadzi do zgodnej przestrzennie pierwszej klatki. |

Dodatkowo traktowałbym **32–38 mm jako ogniskową neutralną**, której przez kilka pierwszych filmów warto świadomie unikać.

---

### C. Trzynaście scenariuszy

Przyjmuję stałe rozmiary powracających postaci. Wymiary obiektów oznaczają docelową wysokość, chyba że zaznaczam inaczej. Ślimak wraz z jeźdźcem ma zawsze 7 m.

Wszystkie historie zakładają ruchy dostępne w podanej bibliotece. W rubryce „Ruch” wskazuję animacje do przygotowania na istniejących częściach. Nie zakładam nowych przegubów.

**Bilans bohaterów — Ślimak 4, olbrzymy 9.**

#### 1. Przejście dla pieszych

- **Świat:** szosa
- **Obiekty:** Kolos 45 m, Ślimak 7 m, Kocioł 6 m, Orzech 5 m.
- **Bohater:** Kolos. **Ślimak:** świadek.

Kolos chce przenieść pięść, na której się podpiera, na drugą stronę szosy. Za każdym razem, kiedy ją podnosi, pod spodem przejeżdża kolejny pojazd. Wreszcie pozostaje w niewygodnej pozycji, a odjazd kamery ujawnia, że powstał ogromny wiadukt, pod którym pojazdy zaczynają jeździć w obie strony.

- **Kamera:** zaczynamy tuż nad asfaltem pod ciemnym sklepieniem, kończymy wznoszącym się odjazdem odsłaniającym całą pozę Kolosa.

- **Ruch:** Kolos — przeniesienie ciężaru, uniesienie i zawahanie pięści, stabilizacja ramion.

#### 2. Ogrodnik

- **Świat:** aleja
- **Obiekty:** Miotlarz 43 m, trzy Sadzonki po 2 m.
- **Bohater:** Miotlarz. **Ślimak:** nieobecny.

Miotlarz maszeruje środkiem alei, kiedy tuż pod jego nogą rozchyla się mała roślina. Ostrożnie omija ją, po czym odkrywa następną i jeszcze jedną. Z góry widzimy, że wielki, niezgrabny mechanizm stoi na czterech nogach w niezwykle delikatnej pozycji, a wszystkie trzy rośliny kwitną bezpiecznie między nimi.

- **Kamera:** seria przyziemnych zbliżeń grożącego zgniecenia, zakończona pionowym kadrem geometrycznej kompozycji nóg i kwiatów.

- **Ruch:** Miotlarz — precyzyjne, niezależne kroki i przechyły korpusu; Sadzonki — rozchylenie liści.

#### 3. Zgubiona gwiazda

- **Świat:** gaj
- **Obiekty:** Bębniak 30 m, Ślimak 7 m.
- **Bohater:** Bębniak. **Ślimak:** świadek.

Mały ognik wymyka się spomiędzy lamp i opada ku ziemi. Bębniak próbuje go zatrzymać na swojej tafli, lecz każde drgnięcie podrzuca go coraz wyżej. Ostatnie odbicie oddaje ognik między lampy, a z góry okazuje się, że cała rozległa tafla Bębniaka była dla niego maleńką trampoliną pośród ogromnych konarów.

- **Kamera:** śledzimy ognik w pionie, stopniowo zwiększając amplitudę przejazdów od kilkudziesięciu centymetrów do kilkudziesięciu metrów, bez odsłaniania końców nici.

- **Ruch:** Bębniak — obniżenie na nogach i drgania tafli; gaj — zsynchronizowany lot ognika i kołysanie lamp.

#### 4. W tę samą stronę

- **Świat:** trąba
- **Obiekty:** Ryjec 38 m, Piechur 46 m.
- **Bohater:** Ryjec. **Ślimak:** nieobecny.

Ryjec zauważa w oddali wirującą trąbę i próbuje ustawić swoje wiertło dokładnie wzdłuż jej osi. Piechur przechodzi pomiędzy nimi, burząc starannie zbudowany obraz, więc Ryjec ponownie ustawia łeb i rozpędza wiertło. Kiedy oba wiry idealnie się łączą, kamera odjeżdża w bok i ujawnia gigantyczną odległość dzielącą małą mechaniczną spiralę od jej atmosferycznego odpowiednika.

- **Kamera:** precyzyjne nałożenie obu wirów teleobiektywem 100 mm, następnie boczna jazda z gwałtownie rosnącą paralaksą.

- **Ruch:** Ryjec — korekty ustawienia łba i rozpędzanie wiertła; Piechur — przejście; trąba — obrót leja.

#### 5. Na barana

- **Świat:** grzbiet
- **Obiekty:** Nosiciel 34 m, Piechur 46 m, Ślimak 7 m.
- **Bohater:** Nosiciel. **Ślimak:** miara skali.

Jeździec Nosiciela próbuje pomachać mijającemu go Piechurowi, lecz ten patrzy wysoko ponad nim. Nosiciel prostuje nogi i unosi swojego pasażera najwyżej, jak potrafi, aż Piechur odpowiada ruchem ramienia. Kamera schodzi po konstrukcji Nosiciela na sam dół, gdzie Pędziwiatr wykonuje dokładnie tę samą próbę zwrócenia na siebie uwagi, podjeżdżając i zawracając u jego stóp.

- **Kamera:** jeden długi zjazd od spotkania dwóch olbrzymów do poziomu drogi ujawnia drugi, znacznie mniejszy poziom tej samej sytuacji.

- **Ruch:** Nosiciel — wyprost nóg, wychylenie jeźdźca i ruch ręki; Piechur — gest ramieniem.

#### 6. Źrenica

- **Świat:** ścieżka
- **Obiekty:** Czaszka 120 m, Ślimak 7 m.
- **Bohater:** Ślimak. **Ślimak:** bohater.

Pędziwiatr dostrzega pomiędzy drzewami ciemny, okrągły otwór i kieruje się ku niemu. Otwór przesuwa się, więc jeździec kilkakrotnie koryguje kierunek, próbując trafić na wprost. Dopiero szeroki kadr ujawnia, że przez cały czas podążał za źrenicą gigantycznego oka, które z równą ciekawością śledziło jego ruchy.

- **Kamera:** pierwsza połowa filmu na 85–100 mm przez szczeliny między pniami, następnie frontalny odjazd do pełnej sylwetki Czaszki.

- **Ruch:** Czaszka — powolne wodzenie oczami za pojazdem.

#### 7. Najdłuższy krok

- **Świat:** szosa
- **Obiekty:** Piechur 46 m, Ślimak 7 m.
- **Bohater:** Piechur. **Ślimak:** miara skali.

Piechur podnosi nogę, żeby zrobić następny krok, ale dokładnie w miejscu lądowania zatrzymuje się Pędziwiatr. Olbrzym próbuje postawić stopę bliżej, potem dalej, za każdym razem powstrzymując ruch, kiedy pojazd zmienia pozycję. W końcu stawia ją daleko przed sobą, a widok z góry ujawnia, że cała długa podróż Ślimaka odbyła się w obrębie jednego kroku.

- **Kamera:** prowadzimy dwie równoległe narracje — szybki pościg tuż przy asfalcie i niemal nieruchomy profil uniesionej nogi — łącząc je dopiero w pionowym finale.

- **Ruch:** Piechur — jeden przeciągnięty krok z kilkoma zmianami miejsca lądowania i zachowaniem równowagi.

#### 8. Pod dachem

- **Świat:** trąba
- **Obiekty:** Płyta 135 m, Ślimak 7 m.
- **Bohater:** Ślimak. **Ślimak:** bohater.

Pędziwiatr jedzie rozgrzaną, jasną drogą i dostrzega przed sobą wąski pas cienia. Wjeżdża w niego, zatrzymuje się, po czym rusza dalej w poszukiwaniu drugiego brzegu. Kamera wznosi się ponad drogę i odkrywa, że cały widoczny odcinek podróży mieści się pod jednym wystającym narożnikiem olbrzymiej Płyty.

- **Kamera:** długo utrzymujemy górną krawędź kadru poniżej źródła cienia, a w finale wykonujemy pionowy przejazd wzdłuż krawędzi skalnej.

- **Ruch:** brak.

#### 9. Dyrygent

- **Świat:** gaj
- **Obiekty:** Blaszak 36 m.
- **Bohater:** Blaszak. **Ślimak:** nieobecny.

Blaszak próbuje uspokoić sześć kołyszących się w różnych kierunkach lamp. Każdym ruchem ramienia porządkuje wahnięcie następnej, aż wszystkie poruszają się razem. Kamera wycofuje się za konar i ujawnia, że olbrzym sam zaczął wykonywać dokładnie taki sam ruch wahadłowy jak najmniejsza z lamp.

- **Kamera:** montaż zgodnych ruchów dłoni i lamp przechodzi w nieruchomy, symetryczny plan całego układu.

- **Ruch:** Blaszak — prowadzenie ramion, przechyły tułowia i głowy; gaj — stopniowa synchronizacja sześciu wahadeł.

#### 10. Kropla

- **Świat:** grzbiet
- **Obiekty:** Misa 110 m, Ryjec 38 m, Ślimak 7 m.
- **Bohater:** Ryjec. **Ślimak:** świadek.

Ryjec dostrzega pod krawędzią Misy wiszącą kroplę i próbuje dosięgnąć jej końcem wiertła. Wiertło rozpędza się, kropla zaczyna drżeć, a Ryjec ostrożnie cofa łeb. Kiedy kamera schodzi na poziom Pędziwiatra, okazuje się, że niewielka dla Ryjca kropla ma rozmiar całego pojazdu.

- **Kamera:** powtarzamy niemal identyczny kadr kropli z dwóch wysokości, zmieniając obecny w nim punkt odniesienia.

- **Ruch:** Ryjec — wysunięcie łba, obrót wiertła i cofnięcie; Misa — delikatne wychylenie kropli.

#### 11. Pobudka

- **Świat:** szosa
- **Obiekty:** Twierdza 155 m, Blaszak 36 m, Ślimak 7 m.
- **Bohater:** Blaszak. **Ślimak:** miara skali.

Blaszak dostrzega w mgle niewielki świetlny prostokąt i macha do niego ręką. Prostokąt odpowiada błyskiem, więc Blaszak powtarza gest coraz szerzej. Kamera przejeżdża pod wiszącą Twierdzą i ujawnia, że rozmówcą olbrzyma jest pojedynczy ekran w ścianie obiektu wielkiego jak góra.

- **Kamera:** zaczynamy ciasnym kadrem dłoni i światła, kończymy przejazdem spod masywu ku jego zewnętrznej krawędzi, z Blaszakiem malejącym w oddali.

- **Ruch:** Blaszak — kolejne gesty ramieniem i głową; Twierdza — odpowiedzi jasnością ekranu.

#### 12. Czerwona nić

- **Świat:** aleja
- **Obiekty:** Nosiciel 34 m, Kolos 45 m.
- **Bohater:** Nosiciel. **Ślimak:** nieobecny.

Nosiciel próbuje przedostać się w stronę słupa światła, ale drogę przecina ogromne opuszczone ramię Kolosa. Jego jeździec wyciąga rękę, a Kolos powoli opuszcza dłoń do wysokości pasażera. Dopiero zbliżenie pokazuje, że dłoń wielkości całego jeźdźca zatrzymała się tuż przy jego maleńkiej dłoni, żeby się przywitać; po spotkaniu Kolos podnosi ramię i otwiera drogę.

- **Kamera:** ruch od monumentalnej przeszkody przez twarz pozbawionego mimiki jeźdźca do ekstremalnego zbliżenia dwóch nierównych dłoni.

- **Ruch:** Nosiciel — zatrzymanie, wychylenie pasażera i wyciągnięcie ręki; Kolos — kontrolowane opuszczenie i obrót dłoni.

#### 13. Droga do końca świata

- **Świat:** ścieżka
- **Obiekty:** Czaszka 160 m, Brama 11 m, Ślimak 7 m.
- **Bohater:** Ślimak. **Ślimak:** bohater.

Pędziwiatr jedzie ku Bramie, za którą widać jasną szczelinę pośród ciemnych skał. Przejeżdża przez nią i zatrzymuje się przed następną, wielokrotnie większą ciemną formą. Powolne odsłonięcie pokazuje, że Brama, droga i cały widoczny las mieszczą się przed dolną częścią twarzy Czaszki, a szczelina była przestrzenią między jej zębami.

- **Kamera:** kolejne frontalne kadry zagnieżdżonych otworów, potem długi odjazd połączony z uniesieniem kamery aż do oczu.

- **Ruch:** Brama — obrót oka za przejeżdżającym pojazdem; Czaszka — spojrzenie w dół.

---

#### Uwagi produkcyjne do scenariuszy

- **Forma geologiczna może stać poza drogą.** Jej podstawa może być poza centralnym pasem, a nad drogą znajduje się tylko przewieszenie, cień lub fragment sylwetki.
- **Nie trzeba pokazywać całych 200 m wysokości.** Niekiedy brak szczytu w kadrze daje lepszy efekt.
- W filmach 3, 5, 6, 8, 10, 12 i 13 sprawdziłbym najpierw fizyczny zasięg ruchów i geometrię modeli w jednej próbnej kompozycji. Szczególnie głęboko osadzone oczy Czaszki i położenie kropli Misy.
- W filmach 6 i 13 Czaszka pozostaje frontalna przez cały czas.
- Pętle budowałbym przez zasłonięcie obiektywu nogą, pniem, ciemnym otworem albo powrót do detalu. Nie każda historia musi kończyć się cofnięciem wszystkich postaci na pozycje startowe.

Przyjąłem, że nieznane historie, dla których podano wyłącznie nazwy katalogów, mogą zawierać dodatkowe pomysły. Nie da się wykluczyć zbieżności z ich niewidoczną treścią.

---

### D. Jeden świat i powracające postacie

**Zdecydowanie tak.** Widzę tę serię jako opowieści z jednej krainy, w której istnieje kilka pięter wielkości.

| Poziom | Wielkość | Mieszkańcy |
|---|---:|---|
| Drobne życie | 0,5–3 m | Ogniki, sadzonki, drobne elementy otoczenia |
| Podróżnicy | 5–10 m | Ślimak, Kocioł, Orzech |
| Olbrzymy | 30–60 m | Siedem powracających postaci |
| Krajobraz | 80–200 m | Czaszka, Misa, Płyta, Twierdza |

Najciekawsze jest to, że każdy mieszkaniec może być jednocześnie olbrzymem dla kogoś mniejszego i drobiną dla kogoś większego.

#### Biblia siedmiu olbrzymów

| Postać | Wysokość | Charakter wyrażany ruchem |
|---|---:|---|
| **Kolos** | 45 m | Jest niezwykle uprzejmy i zawsze woli sam znieruchomieć w niewygodnej pozycji, niż komukolwiek przeszkodzić. |
| **Blaszak** | 36 m | Próbuje nawiązać kontakt ze wszystkim, co się świeci albo porusza, wykonując coraz bardziej rozbudowane gesty. |
| **Ryjec** | 38 m | Każde nieznane zjawisko musi zbadać końcem wiertła, choć tuż przed kontaktem często brakuje mu odwagi. |
| **Bębniak** | 30 m | Jest opiekuńczy i sprężysty, a kiedy coś spada, odruchowo próbuje to podtrzymać. |
| **Nosiciel** | 34 m | Spełnia zachcianki swojego małego pasażera, nawet gdy wymaga to od całej konstrukcji ogromnego wysiłku. |
| **Miotlarz** | 43 m | Ma obsesję na punkcie precyzyjnego stawiania nóg i nigdy nie chce naruszyć tego, co znajduje się pod nimi. |
| **Piechur** | 46 m | Jest wiecznie w drodze i dopiero obecność mniejszych stworzeń potrafi przerwać jego miarowy marsz. |

Ślimak pozostałby **łącznikiem między historiami**. Czasem prowadzi akcję, czasem przypadkiem w nią wjeżdża, czasem jego nieobecność pozwala nam poznać życie olbrzymów.

#### Geografia serii

Ustaliłbym prostą mapę sąsiedztwa:

**Gaj → Ścieżka → Grzbiet → Aleja → Szosa → Trąba**

Każde miejsce dostałoby własną funkcję dramaturgiczną.

- **Gaj** — bliskość, światło, delikatność.
- **Ścieżka** — tajemnica, przesłonięcia, odkrycia.
- **Grzbiet** — wysokość, ekspozycja, dalekie sylwetki.
- **Aleja** — rytm, symetria, spotkania.
- **Szosa** — podróż, prędkość, porównanie kroków i kół.
- **Trąba** — najbardziej monumentalne zjawiska i geologia.

Zachowałbym też stały rozmiar poszczególnych form geologicznych, jeżeli mają być rozpoznawalnymi miejscami. W wariantach 6 i 13 proponuję dwie próby wielkości Czaszki do wyboru przed ustaleniem kanonu.

---

### E. Co zrobić najpierw

#### 1. „Najdłuższy krok” — nr 7

Najlepszy manifest nowego kierunku serii.

- Tylko dwie postacie.
- Naturalne wykorzystanie osi Y.
- Skala jest bezpośrednio częścią fabuły.
- Pozwala montować dynamicznie bardzo powolny ruch.
- Testuje najważniejszy problem techniczny, czyli wiarygodny ciężar olbrzyma.

#### 2. „Źrenica” — nr 6

Najlepszy eksperyment operatorski.

- Minimalny koszt animacji.
- Bardzo duża zmiana odczuwanej skali.
- Puenta powstaje dzięki zmianie ogniskowej i kadru.
- Daje możliwość sprawdzenia, czy widz rozumie historię bez dialogów.

Najpierw krótki test widoczności źrenicy między pniami.

#### 3. „Ogrodnik” — nr 2

Najlepszy sprawdzian samodzielności pozostałych bohaterów.

- Ślimak jest całkowicie nieobecny.
- Charakter postaci wynika z choreografii nóg.
- Silny kontrast ciężaru metalu i delikatności rośliny.
- Aleja zapewnia dobrą kompozycję osiową i czytelne tło.

#### Najsłabszy — „W tę samą stronę”, nr 4

Ma interesujący efekt optyczny, ale słabszą motywację bohatera. Bez dodatkowego kontekstu widz może nie zrozumieć, dlaczego Ryjcowi tak zależy na zgraniu wiertła z trąbą.

Zrobiłbym z tego najpierw **20-sekundową etiudę operatorską**. Dopiero po udanym teście rozwijałbym ją do dwóch minut.

---

### F. Ocena prób skali z obrazu 3

**Kierunek jest bardzo dobry.** Szczególnie podoba mi się, że modele zaczynają funkcjonować jako elementy krajobrazu. Największym problemem pozostaje ustawianie małego bohatera blisko kamery, przez co perspektywa częściowo wyrównuje różnicę rozmiarów.

| Próba | Co działa | Co osłabia skalę |
|---|---|---|
| **Szosa + Kolos** | Niska kamera, linie jezdni, pięść przy gruncie, asymetria. | Ślimak jest bardzo duży w kadrze względem oddalonego Kolosa. Przyda się przejazd bezpośrednio obok pięści. |
| **Ścieżka + Czaszka** | Fantastyczne wpisanie twarzy w las, mgła, tajemnica. | Czaszka kończy się stosunkowo nisko względem koron drzew. Powiększyłbym ją do 120–160 m. |
| **Aleja + Miotlarz** | Bardzo dobra perspektywa drogi i ciężar konstrukcji. | Sylwetka zlewa się kolorystycznie z czerwonymi koronami, a Ślimak zasłania istotny fragment nóg. |
| **Grzbiet + Misa** | Ciekawa obietnica czegoś ogromnego za wzgórzem. | Korona drzewa niemal przejmuje sylwetkę Misy. Trudno odczytać jej kształt i wysokość. |
| **Trąba + Płyta** | Najlepszy obraz geologicznej monumentalności. Dwie wielkie formy budują niezwykłą przestrzeń. | Brakuje pośredniej miary skali przy podstawie Płyty. Idealnie pasowałby tam Piechur. |
| **Gaj + Bębniak** | Piękne światło, intymność, bardzo dobry kontakt między postaciami. | Bębniak wygląda na dużego towarzysza Ślimaka. Zwiększyłbym go do 30–35 m i pokazał kamerę między nogami. |
| **Trąba + Piechur** | Najbardziej czytelna sylwetka olbrzyma i bardzo dobre tło. | Zbyt podobna wysokość ekranowa Ślimaka i odległego Piechura. Potrzebny kadr ich mijania. |
| **Szosa + Twierdza** | Świetna atmosfera, zawieszenie nad drogą, światło we mgle. | Twierdza wygląda jeszcze jak odległy pojazd. Potrzebny przejazd pod spodem, przy którym jej krawędzie wyjdą poza kadr. |

#### Najważniejsza korekta operatorska

W obecnych próbach proporcje wysokości ekranowej Ślimaka i olbrzyma bywają zbliżone do **1:2**, choć fizycznie wynoszą około **1:6**.

Przy szerokim obiektywie to naturalny skutek różnicy odległości.

Dlatego dla każdej ważnej postaci zrobiłbym trzy obowiązkowe kadry referencyjne:

1. **Wspólna płaszczyzna — 50 mm.** Ślimak bezpośrednio przy nodze olbrzyma, obie podstawy widoczne.
2. **Doświadczenie skali — 18–22 mm.** Kamera na wysokości 0,5–1 m, przejazd tuż przy nodze, górna część olbrzyma poza kadrem.
3. **Odwrócenie perspektywy — 35–50 mm.** Kamera na wysokości głowy olbrzyma, Ślimak jako niewielki poruszający się punkt na drodze.

**Największa szansa tej serii leży w zmianie punktu widzenia.** Ten sam odcinek drogi może być dwuminutową wyprawą Pędziwiatra, jednym krokiem Piechura i drobną szczeliną u podstawy Czaszki. To wystarcza do zbudowania własnego, rozpoznawalnego języka filmowego.
