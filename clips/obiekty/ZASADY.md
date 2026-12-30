# Biblioteka obiektów: zasady

Obiekt to model 3D zbudowany kodem na podstawie obrazu. Filmy importują obiekt i dodają ruch, światło i kamerę.
Kod jest źródłem. Pliki w `out/` są wynikiem i można je zawsze odtworzyć.

## Podział pracy
- Sesja „obiekty” tworzy pliki tylko w `clips/obiekty/`.
- Sesja „filmy” pracuje w `clips/slimak-pustkowie/` i `clips/slimak-odbicia/`. Sesja „obiekty” tylko czyta te katalogi.
- Zmiana w tych dwóch katalogach może zepsuć film w trakcie renderu, bo każde ujęcie czyta kod od nowa. Potrzebną zmianę narzędzia zgłoś użytkownikowi.
- Jeden Blender naraz. Karta ma 8 GB, a druga sesja może renderować film. Używaj `podglad.sh`, bo czeka na swoją kolej.
- Nie używaj `git stash` i nie zmieniaj gałęzi. Obie sesje mają wspólny katalog roboczy i wspólny indeks git.

## Commit i push
- Sesja „obiekty” zapisuje i wypycha tylko `clips/obiekty/`. Sesja „filmy” zapisuje i wypycha katalogi filmów.
- Rób commit i push po każdym obiekcie, który przeszedł test, `ruff` i recenzję. To jest stała zgoda użytkownika. Nie zapisuj obiektów w połowie pracy.
- Zawsze podaj ścieżkę: `git add clips/obiekty/<pliki>`, potem `git commit -m "feat(clips): ..." -- clips/obiekty`. Nie używaj `git add -A` ani `git add .` w katalogu głównym.
- Opis commita jest po polsku, w stylu conventional commits. Nigdy nie używaj `--no-verify`. Gdy hak zgłosi błąd, popraw go.
- Hak ma starszą wersję `ruff`. Sprawdź przed commitem: `uvx ruff@0.12.5 check .` i `uvx ruff@0.12.5 format --check .`.
- Push: `git push origin emdash/animacja-0mxyd`. Nigdy nie używaj `--force`. Gdy push zostanie odrzucony, zatrzymaj się i napisz do użytkownika.
- Nie zatrzymuj procesów Blendera, których nie uruchomiłeś.

## Katalogi
Obiekt leży w katalogu według tego, czym jest. Nazwa obrazu jest w `PATTERN`, a film nie ma wpływu na katalog.

| Katalog | Co zawiera |
|---|---|
| `postacie/` | istoty i jeźdźcy z pojazdami |
| `glowy/` | twarze, głowy, profile |
| `lampy/` | rzeczy, których główną cechą jest światło |
| `przyroda/` | rośliny, kamienie, muszle |
| `budowle/` | wieże, bramy, twierdze, rampy |
| `instrumenty/` | instrumenty muzyczne |
| `maszyny/` | urządzenia i pojazdy bez postaci |
| `swiaty/` | tła `swiat_<nazwa>.py` |
| `narzedzia/` | wspólne moduły, na przykład `kamien.py` i `zielnik.py` |

- W katalogu głównym zostają: `zaplecze.py`, `podglad.py`, `podglad.sh`, `galeria.py`, `test_obiekty.py`, `ruff.toml`, `ZASADY.md`.
- Katalog powstaje razem z pierwszym plikiem. Nie twórz pustych katalogów ani dalszych podkatalogów.
- Nowy rodzaj katalogu dodaj dopiero wtedy, gdy trzy obiekty nie pasują do tabeli. Zapisz go w tabeli i w meldunku.
- Nazwa obiektu jest jedyna w całej bibliotece. `zaplecze.py` dodaje wszystkie katalogi do ścieżki, więc film pisze `import banka` i nie zna katalogu.
- `podglad.sh` i test przyjmują samą nazwę obiektu. Wyniki są zawsze w `out/<nazwa>/`.
- `out/galeria.html` pokazuje miniatury wszystkich obiektów według katalogów. Tworzy ją `galeria.py` z arkuszy i z pól `PATTERN`, `SIZE`, `PARTS`. Uruchom go po każdym nowym obiekcie.

## Jeden obiekt = jeden plik
Wzór: `przyroda/muszla.py`. Nazwa pliku jest krótką polską nazwą obiektu bez polskich znaków, na przykład `latarnia.py`.
Nazwa nie może się powtarzać w `clips/slimak-pustkowie/` i `clips/slimak-odbicia/`.

Plik zawiera:
- dwie linie `ABOUTME:` (co to jest, co się rusza),
- `import zaplecze` jako pierwszy import,
- `PATTERN`: nazwa pliku obrazu i najważniejsze cechy wzoru,
- `SIZE`: wymiary w metrach (x, y, z); wartość podaje `podglad.sh`,
- `PARTS`: nazwy ruchomych części,
- `VIEW` (tylko gdy ważny jest wierzch): o ile stopni kamera podglądu patrzy w dół, na przykład 30,
- `figure()`: buduje obiekt i zwraca pusty obiekt główny o nazwie pliku.

## Układ i nazwy
- Główny obiekt jest w punkcie 0. Obiekt stoi na z = 0. Widz jest po stronie −y.
- Pojazdy i zwierzęta jadą w stronę +x. Twarze patrzą na widza, w stronę −y.
- Pędziwiatr z pojazdem ma około 7 m wysokości. Dobierz skalę do niego albo opisz inną w `ABOUTME`.
- Każda nazwa siatki, pustego obiektu i materiału zaczyna się od nazwy pliku: `latarnia_szyba`.
- Ruchoma część jest osobnym obiektem. Jej punkt 0 leży w osi obrotu.
- Długa część (róg, kabel, kolec) ma atrybut `s` od nasady (0) do końca (1). `forma.tube` ustawia go sama.
- Bez ruchu, świateł, kamery, nieba i podłoża. To należy do filmu.
- Czerwone światło pozostaw dla wiadomości z filmu „Nadajnik”.

## Światy (tła)
Świat to plik `swiaty/swiat_<nazwa>.py`. Wzór: `swiaty/swiat_rownina.py`. Buduj świat, gdy obraz ma ciekawe tło, światło albo krajobraz.
- `figure()`: dalekie rzeczy, na przykład skały, wieże, las. Środek sceny (około 40 m) zostaw pusty dla postaci.
- `mood(scroll=None, light=1.0)`: niebo, podłoże, mgła i lampy. `scroll` przesuwa podłoże podczas jazdy, `light` mnoży moc lamp i jasność nieba.
- `CAMERA`: miejsce, cel i ogniskowa pierwszego widoku.
- `podglad.sh` robi dla świata jeden szeroki obraz.
- Rzecz, którą można użyć osobno (wieża, drzewo, drzwi), zrób jako obiekt. Świat może ją importować.

## Jedna sesja, jeden obiekt po drugim
- Buduj obiekty po kolei we własnym kontekście. Styl jest wtedy spójny, a karta graficzna i tak obsługuje jeden podgląd naraz.
- Agentów użyj tylko wtedy, gdy czekają więcej niż trzy obrazy i masz ścieżki do ich plików. Najwyżej dwóch agentów naraz: jeden obraz i jeden nowy plik na agenta.
- Po pracy agenta sam obejrzyj arkusz i uruchom test. Tylko główna sesja zmienia tabelę w tym pliku.
- Z jednego obrazu zrób zwykle jeden główny obiekt i, jeżeli warto, jeden świat.

## Niezależna recenzja
Autor nie ocenia sam siebie. Każdy obiekt i świat z obrazu ocenia Claude Opus 5.6 w nowej, osobnej sesji, zanim trafi do commita. Jedna recenzja obejmuje jeden obiekt. Gdy recenzja trwa, buduj następny obiekt.
- Recenzent dostaje w pytaniu ścieżki trzech plików: obraz wzorcowy, arkusz podglądu i plik modelu. Pytanie każe mu obejrzeć oba obrazy narzędziem Read. Nie podawaj mu swojej oceny.
- Każda recenzja i każda druga runda to nowa sesja. Nie używaj podagenta, `--continue` ani `--resume`: recenzent nie może znać Twojej rozmowy.
- Polecenie, uruchamiane w `clips/obiekty`: `claude -p --model claude-opus-5-6 --tools "Read,Grep,Glob" --strict-mcp-config --no-session-persistence --add-dir <katalog obrazu> < <pytanie> > <plik wyniku>`. Recenzent tylko czyta pliki. Uruchom je w tle, z limitem 25 minut. Sprawdź kod wyjścia i to, czy wynik nie jest pusty.
- Pytanie: (1) czy widz rozpozna wzór: tak, częściowo, nie; (2) które z 3–5 cech wzoru są widoczne, a których brakuje; (3) najwyżej trzy poprawki, od najważniejszej; (4) błędy geometrii: dziury, przenikanie, wiszące części.
- Popraw potwierdzone uwagi i zrób nowy arkusz. Gdy ocena to „nie”, powtórz recenzję. Najwyżej dwie rundy, potem zapytaj użytkownika.
- Gdy nie zgadzasz się z uwagą, zapisz powód w meldunku.
- Wynik wpisz do tabeli gotowych obiektów w kolumnie „Uwagi”: `recenzja: tak` albo `recenzja: częściowo`.
- Recenzentowi przekazuj tylko obrazy i modele klipów. Nie przekazuj danych osobowych ani firmowych.

## Meldunki do sesji „filmy”
Po każdym gotowym obiekcie wyślij `SendMessage` do `filmy`: nazwa, katalog, co to jest, wymiary, ruchome części, nazwy świecących materiałów, ścieżka arkusza, stan testu, wynik recenzji i liczba gotowych obiektów.
Gdy gotowych jest 7 obiektów z obrazów (bez przykładów), sesja „filmy” pisze scenariusz i buduje film około 3 minut.
Po meldunku nie zmieniaj nazwy, wymiarów ani `PARTS` obiektu. Jeżeli zmiana jest konieczna, wyślij meldunek.

## Narzędzia
Nie kopiuj ich. Przeczytaj nagłówki funkcji przed pracą.
- `forma.py`: bryły jako siatki: `tube`, `lathe`, `shell`, `ball`, `box`, `folds`, `gather`.
- `rzezba.py`: glina `Clay`: `add`, `cut`, `carve`, `shape`. Dobra dla ciał, twarzy i skał.
- `czesci.py`: włosy, skorupa z części maszyn, kamienie, łańcuch.
- `glowa.py`: ludzka twarz z parametrami.
- `zielnik.py`: liście `leaf`, `aim`, powierzchnia `sheet`; materiały `light`, `halo`, `bubble`, `lit`, `leaf_paint`.
- `kamien.py`: pumeks `pumice`, nierówności `rough`, taśma `strap`, blask lampy na kamieniu `warm`, brak blasku `cold` (użyj go dla brył z `lathe`, `ball` i `sheet`).
- `deska.py`: deska o dowolnym obrysie `outline`, `board`; `beads`, `coil`, `dial`, `strings`, `swirls`; rzeźbiony materiał `carved`.
- `mechanika.py`: części maszyn i budowli `block`, `ribbed`, `barrel`, `disc`, `hand`, `grille`, `bolts`, `spring`, `drips`, `spires`, `loft`; materiał `rust`.
- `przegub.py`: nogi, które się zginają. `Leg` opisuje biodro, kolano i stopę, `step(noga, along, up)` podaje kąty dla ruchu stopy, `hook` zgina miękką siatkę wokół pustego obiektu.
- `kola.py`: opona z bieżnikiem `tyre` i piasta z pierścieniami `hub`; oś y, punkt 0 w środku koła.
- `las.py`: pień z korą `trunk`, nagie gałęzie `crown`, droga `ribbon` wzdłuż linii punktów, bruk `paving`.
- `pogoda.py`: niebo i podłoże świata w jednym wywołaniu `weather`, z parametrem `light`.
- `kit.py`: `empty`, `add`, `paint`, `glass`, `merge`, `cut`.
- Przykłady: `slimak-odbicia/budowle.py`, `slimak-odbicia/glowy.py`, `slimak-pustkowie/jajonosz.py`.

## Styl
- Surrealistyczne malarstwo olejne: matowe, zużyte powierzchnie, plamy, zmarszczki, złamane kolory.
- Najpierw kontur i proporcje, potem duże części, na końcu faktura. Filtr malarski w filmie usuwa drobne szczegóły.
- Zachowaj cechy, po których widz rozpozna obraz. Wypisz je, zanim zaczniesz modelować.
- Zwykle wystarcza 200 000 ścian. Test dopuszcza mniej niż 600 000.

## Praca nad obiektem
1. Obejrzyj obraz. Wypisz 3–5 cech rozpoznawczych i ruchome części. Wybierz katalog.
2. Utwórz plik z `PATTERN`, `SIZE`, `PARTS`. Test musi najpierw nie przejść: `uv run python -m pytest . -k <nazwa>`.
3. Zbuduj model. Uruchom `./podglad.sh <nazwa>` i obejrzyj `out/<nazwa>/arkusz.png` obok wzoru.
4. Poprawiaj, aż cechy z punktu 1 będą widoczne. Zwykle potrzeba od dwóch do czterech prób.
5. Wpisz `SIZE`. Uruchom test, `uv run ruff check .` i `uv run ruff format .`.
6. Dopisz wiersz do tabeli poniżej, uruchom `galeria.py` i pokaż arkusz użytkownikowi.
7. Zrób niezależną recenzję obiektu, popraw uwagi, potem zrób commit i push tego obiektu.

Obrazów wzorcowych nie zapisuj w repozytorium. Nie modeluj podobizny prawdziwej osoby.

## Gotowe obiekty
| Katalog | Obiekt | Wzór | Ruchome części | Uwagi |
|---|---|---|---|---|
| przyroda | `muszla` | własny | `muszla_rog_l`, `muszla_rog_r` | przykład kontraktu |
| swiaty | `swiat_rownina` | własny | brak | przykład świata |
| lampy | `banka` | light buble_1 | `banka_wahadlo`, `banka_krazek` | `figure(look=...)`: `bursztyn`, `zielen`, `roza`; `build()` do użycia w świecie; recenzja: tak |
| przyroda | `sadzonka` | light buble_2 | `sadzonka_lisc_0`–`5`, `sadzonka_dysk`, `sadzonka_szyba` | liście mają `s` od 0 do 1; recenzja: tak |
| lampy | `zyrandol` | light buble_7 | `zyrandol_tarcza_0`–`6` | tarcza kołysze się od góry taśmy; recenzja: tak |
| glowy | `glowica` | stone Beksiński_2 | `glowica_wahadlo` | blask lampki jest zapisany na kamieniu; recenzja: tak |
| glowy | `profil` | stone Beksiński_5 | `profil_plomien` | ogólny profil, nie portret; blask zapisany na kamieniu; recenzja: częściowo |
| przyroda | `petla` | stone Dali_1 | `petla_luk`, `petla_kamyk`, `petla_zab`, `petla_stozek`, `petla_slonce_gora`, `petla_slonce_dol` | blask zapisany na kamieniu; recenzja: tak |
| przyroda | `kamienie` | stone hiperrealistic_0 | `kamienie_0`–`62` | 0–2 stoją, reszta wisi w powietrzu; recenzja: częściowo |
| lampy | `zarnik` | stone hiperrealistic_9 | `zarnik_kula_0`–`2` | 0 stoi na słupie; recenzja: tak |
| instrumenty | `lutnie` | itoito 57247846_6 | `lutnie_0`–`2` | wiszą i kołyszą się od końca gryfu; recenzja: częściowo |
| instrumenty | `gitary` | itoito 3510b88e_3 | `gitary_0`–`10` | 0–5 gitary, 6–10 skrzynki; punkt 0 na stopie; recenzja: częściowo |
| swiaty | `swiat_gaj` | light buble_1 | `swiat_gaj_lampa_0_wahadlo`–`5`, `swiat_gaj_ognik` | łuk z konarów z lampami, trawa, las; recenzja: tak |
| swiaty | `swiat_namiot` | light buble_2 | `swiat_namiot_luka` | wnętrze z tkaniny; `luka` świeci w szwie; recenzja: częściowo |
| swiaty | `swiat_sciana` | stone hiperrealistic_0 i _9 | brak | ściana z kamieniami, 30 m od środka; recenzja: częściowo |
| maszyny | `kolos` | itoito a1ce3d53_1 | `kolos_tulow`, `kolos_ramie_l`, `kolos_przedramie_l`, `kolos_dlon_l`, `kolos_ramie_p`, `kolos_przedramie_p`, `kolos_dlon_p`, `kolos_noga`, `kolos_golen`, `kolos_piesc`, `kolos_noga_tyl`, `kolos_golen_tyl_kolano`, `kolos_stopa_tyl_kostka` | recenzja: tak |
| maszyny | `blaszak` | itoito e0c4a894_4 | `blaszak_tulow`, `blaszak_glowa`, `blaszak_ramie_l`, `blaszak_dlon_l`, `blaszak_ramie_p`, `blaszak_dlon_p`, `blaszak_rekaw`, `blaszak_linka`, `blaszak_biodro_l`, `blaszak_golen_l`, `blaszak_kostka_l`, `blaszak_biodro_p`, `blaszak_golen_p`, `blaszak_kostka_p` | recenzja: tak |
| postacie | `nosiciel` | itoito e0c4a894_3 | `nosiciel_jezdziec`, `nosiciel_reka_l`, `nosiciel_reka_p`, `nosiciel_noga_0`, `nosiciel_noga_1`, `nosiciel_noga_2`, `nosiciel_kolano_0`, `nosiciel_kolano_1`, `nosiciel_kolano_2`, `nosiciel_stopa_0`, `nosiciel_stopa_1`, `nosiciel_stopa_2`, `nosiciel_kabel` | jeździec ma dwoje bursztynowych oczu pod daszkiem i spiczasty kaptur, patrzy w −x; recenzja: częściowo |
| maszyny | `piechur` | itoito d2dabdf5_0 | `piechur_tulow`, `piechur_czapa`, `piechur_ramie_l`, `piechur_ramie_p`, `piechur_noga_l`, `piechur_golen_l`, `piechur_noga_p`, `piechur_golen_p`, `piechur_kostka_l`, `piechur_kostka_p`, `piechur_plecy` | rury i węże na `piechur_plecy`; recenzja: tak |
| maszyny | `kociol` | itoito 3df9b1aa_6 | `kociol_korpus`, `kociol_kolo_0`, `kociol_kolo_1`, `kociol_kolo_2`, `kociol_kolo_3`, `kociol_korba`, `kociol_pokretlo`, `kociol_komin` | koła obracają się wokół osi x; recenzja: tak |
| maszyny | `zamiatacz` | itoito 76b74ed7_6 | `zamiatacz_glowa`, `zamiatacz_oko_l`, `zamiatacz_oko_p`, `zamiatacz_miotla`, `zamiatacz_noga_l`, `zamiatacz_noga_p`, `zamiatacz_kabel` | miotła kołysze się od barku; recenzja: tak |
| postacie | `ryjec` | itoito 5ab4e544_6 | `ryjec_tulow`, `ryjec_leb`, `ryjec_wiertlo`, `ryjec_iskra` | `ryjec_wiertlo` obraca się wokół osi x; płomień świeci; recenzja: częściowo |
| instrumenty | `basetla` | itoito 3600effe_1 | `basetla_korpus`, `basetla_struny`, `basetla_totem`, `basetla_stela` | recenzja: częściowo |
| budowle | `brama` | itoito 96dfab98_3 | `brama_piszczalki`, `brama_oko`, `brama_beben`, `brama_galka_0`, `brama_galka_1` | 11 m; przejazd u dołu; recenzja: tak |
| budowle | `misa` | itoito 5489c1f8_3 | `misa_maszty`, `misa_iglice`, `misa_krople`, `misa_kropla` | 16 m; recenzja: tak |
| budowle | `plyta` | itoito 5489c1f8_4 | `plyta_iglice`, `plyta_krople`, `plyta_korzenie` | 15 m; recenzja: częściowo |
| budowle | `twierdza` | itoito ee66375f_1 i _6 | `twierdza_zar`, `twierdza_ekran`, `twierdza_sople`, `twierdza_antena` | wisi w powietrzu; `twierdza_zar` i `twierdza_ekran` świecą; recenzja: częściowo |
| budowle | `kolyska` | itoito 6878043e_4 | `kolyska_siec`, `kolyska_krople` | `kolyska_siec` kołysze się od belki; recenzja: tak |
| swiaty | `swiat_przepasc` | itoito 7c8436c1_0 | `swiat_przepasc_wieze`, `swiat_przepasc_sople` | podłogą jest pomost, `scroll` nie działa; wieże świecą, `light` je przyciemnia; recenzja: częściowo |
| maszyny | `muchomor` | itoito 61883bb9_5 | `muchomor_kopula`, `muchomor_skrzynka`, `muchomor_strzepy`, `muchomor_kolo_0`, `muchomor_kolo_1`, `muchomor_kolo_2`, `muchomor_kolo_3` | koła obracają się wokół osi y; skrzynka jest częścią kopuły; recenzja: tak |
| maszyny | `miotlarz` | itoito 32b7e943_2 | `miotlarz_korpus`, `miotlarz_noga_0`, `miotlarz_noga_1`, `miotlarz_noga_2`, `miotlarz_noga_3`, `miotlarz_kolano_0`, `miotlarz_kolano_1`, `miotlarz_kolano_2`, `miotlarz_kolano_3`, `miotlarz_stopa_0`, `miotlarz_stopa_1`, `miotlarz_stopa_2`, `miotlarz_stopa_3`, `miotlarz_czapka`, `miotlarz_drut` | nogi i czapka są podrzędne wobec korpusu; korpus stoi na pustym obiekcie obróconym o 44°; recenzja: tak |
| budowle | `kubel` | itoito 66fe0dac_6 | `kubel_wieza`, `kubel_kula`, `kubel_ramie_l`, `kubel_ramie_p`, `kubel_krople` | unosi się nad ziemią, najniższe nici są przy z = 0; ramiona mają punkt 0 przy kadłubie; recenzja: tak |
| swiaty | `swiat_aleja` | itoito ff2dc4f9_6 | `swiat_aleja_slup` | słup światła `swiat_aleja_slup` świeci; prosta droga wzdłuż y, x od −7 do 7; recenzja: tak |
| budowle | `krag` | itoito 941948a9_2 | `krag_widok`, `krag_wlosie`, `krag_stopnie` | obraz w otworze `krag_widok` świeci; pokazuj od przodu, tył jest gładki; po recenzji: duże płyty, kręte stopnie; recenzja: częściowo |
| swiaty | `swiat_traba` | itoito 899edd41_0 | `swiat_traba_lej` | lej, rdzeń i chmura świecą (`swiat_traba_pyl`, `swiat_traba_rdzen`, `swiat_traba_chmura`); lej może obracać się wokół z; droga na wysokości ok. 0,1 m; dwie rundy; recenzja: tak |
| maszyny | `walcownik` | itoito 8606b58b_2 | `walcownik_walec`, `walcownik_plyta`, `walcownik_kolo_0`, `walcownik_kolo_1`, `walcownik_kolo_2`, `walcownik_kolo_3` | walec i koła obracają się wokół y; płyta ma zawias z przodu, większy kąt y podnosi jej tył; jedzie w +x, więc widok od −y jest lustrzany do wzoru; recenzja: tak |
| swiaty | `swiat_szosa` | itoito 899edd41_5 | `swiat_szosa_drzewa` | chmura `swiat_szosa_klab_*` to półprzezroczyste kule; droga na wysokości ok. 0,2 m, x od −9 do 9; po recenzji: chmura w kształcie klina, pobocze, brzegi; recenzja: częściowo |
| swiaty | `swiat_grzbiet` | itoito 442ed759_0 | `swiat_grzbiet_liscie` | `swiat_grzbiet_liscie` może poruszać wiatr; bloki stoją przy brzegach drogi, środek jest wolny; po recenzji: korony, bloki, podstawy pni, niebo; recenzja: częściowo |
| swiaty | `swiat_fala` | itoito 899edd41_6 | `swiat_fala_wlosie` | `swiat_fala_wlosie` to łuski na krawędzi fali; środek drogi jest wolny; po recenzji: sylwetka, mrok u podstawy, pręga i słup; recenzja: częściowo |
| maszyny | `lazik` | itoito 8606b58b_0 | `lazik_wieza`, `lazik_klatka`, `lazik_zderzak`, `lazik_kolo_0`, `lazik_kolo_1`, `lazik_kolo_2`, `lazik_kolo_3`, `lazik_kolo_4`, `lazik_kolo_5` | przód jest po stronie +x, najlepszy widok to −52°; wieżę obracaj tylko o kilka stopni, bo beczki dotykają kabiny; klatka jest częścią wieży; recenzja: tak |
| swiaty | `swiat_sciezka` | itoito ff2dc4f9_0 | `swiat_sciezka_mech` | `swiat_sciezka_mech` może poruszać wiatr; głazy leżą przy brzegach ścieżki, środek jest wolny; recenzja: tak |
| maszyny | `orzech` | itoito 32b7e943_3 | `orzech_kula`, `orzech_galaz`, `orzech_uchwyt`, `orzech_kolo_0`, `orzech_kolo_1`, `orzech_kolo_2`, `orzech_kolo_3` | kula z gałęzią i uchwytem kołysze się na ramie; koła obracają się wokół osi y; recenzja: tak |
| maszyny | `limuzyna` | itoito 0ede30ee_6 | `limuzyna_walek`, `limuzyna_drut`, `limuzyna_kolo_0`, `limuzyna_kolo_1`, `limuzyna_kolo_2`, `limuzyna_kolo_3` | przód jest po stronie +x, najlepszy widok to −52°; `limuzyna_zar` świeci bursztynowo; koła 0–1 są od strony widza; recenzja: tak |
| maszyny | `kadz` | itoito 32b7e943_6 | `kadz_wieza`, `kadz_oko`, `kadz_noga_0`, `kadz_noga_1`, `kadz_krople` | wieżyczkę obracaj tylko o kilka stopni, bo krople nie są jej częścią; nogi mają punkt 0 w biodrze; recenzja: tak |
| maszyny | `krazownik` | itoito 44ced35f_0 | `krazownik_skrzynka`, `krazownik_lampy`, `krazownik_kolo_0`, `krazownik_kolo_1`, `krazownik_kolo_2`, `krazownik_kolo_3` | przód jest po stronie +x, najlepszy widok to −52°; świecą `krazownik_zar` i `krazownik_zar_srodek` (pomarańczowe); recenzja: tak |
| maszyny | `cysterna` | itoito 322534db_6 | `cysterna_kabina`, `cysterna_maszt`, `cysterna_ramie`, `cysterna_kolo_0`, `cysterna_kolo_1`, `cysterna_kolo_2`, `cysterna_kolo_3` | przód jest po stronie +x, najlepszy widok to −52°; kabina niesie maszt, obracaj ją mniej niż o 90°; recenzja: tak |
| postacie | `bebniak` | itoito 66fe0dac_1 | `bebniak_noga_0`, `bebniak_noga_1`, `bebniak_noga_2`, `bebniak_noga_3`, `bebniak_noga_4`, `bebniak_noga_5`, `bebniak_noga_6`, `bebniak_noga_7`, `bebniak_biodro_0`, `bebniak_biodro_1`, `bebniak_biodro_2`, `bebniak_biodro_3`, `bebniak_biodro_4`, `bebniak_biodro_5`, `bebniak_biodro_6`, `bebniak_biodro_7`, `bebniak_kolano_0`, `bebniak_kolano_1`, `bebniak_kolano_2`, `bebniak_kolano_3`, `bebniak_kolano_4`, `bebniak_kolano_5`, `bebniak_kolano_6`, `bebniak_kolano_7`, `bebniak_tafla`, `bebniak_nici` | nici urywają się na wysokości ok. 13 m, kadruj niżej; tafla może drgać, nogi mają punkt 0 w biodrze; recenzja: tak |
| glowy | `czaszka` | itoito 46a2ec16_3 | `czaszka_galezie`, `czaszka_oko_l`, `czaszka_oko_p`, `czaszka_zrenica_l`, `czaszka_zrenica_p` | tylko widoki od przodu; wzrok prowadzą źrenice, a pod szczęką nie ma przejazdu na wylot; gałęzie może poruszać wiatr; recenzja: tak |
