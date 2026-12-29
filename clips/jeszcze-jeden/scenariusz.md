# „Jeszcze jeden się zmieści” – scenariusz

Scenariusz napisał Codex (Astra). W ujęciach mogą być drobne zmiany: obowiązuje `sceny.py`.

**Zmiany w filmie:** cały film dzieje się w świecie `grzbiet`. Pierwszy i ostatni kadr to oko Kadzi, która pilnuje parkingu. Miejsce między samochodami wyznaczają białe kamyki; kamieni i sadzonki nie ma.

**Katalog:** `jeszcze-jeden`
**Gatunek:** komedia parkingowa, burleska
**Pora:** słoneczny późny poranek
**Światy:** `swiat_grzbiet`, `swiat_rownina`

## Historia

Na szczycie wzgórza Pędziwiatr chce zaparkować między dwiema niezwykle długimi limuzynami. Wolne miejsce jest odrobinę za krótkie, chociaż za każdym razem, kiedy na nie patrzy, wydaje się wystarczające. Pędziwiatr postanawia wjechać w szczelinę prostopadle do pozostałych pojazdów. Oba wielkie samochody kopiują jego pomysł, robiąc tyle miejsca, że pośrodku parkuje jeszcze pękaty Orzech.

**Zdanie widza:** „Przecież oni tam mogli wszyscy stanąć!”

## Obsada — 7 obiektów

| Obiekt | Rola |
|---|---|
| `limuzyna` | Długi, elegancki sąsiad z antenką |
| `krazownik` | Drugi sąsiad, przesadnie poważny |
| `orzech` | Spóźniony klient parkingu i puenta |
| `kadz` | Nieruchoma parkingowa obserwatorka |
| `kamienie` | Naturalny ogranicznik parkingu |
| `sadzonka` | Wyznacza drugi koniec zatoczki |
| `muszla` | Maleńki, od początku poprawnie zaparkowany pojazd |

## Inscenizacja

Droga biegnie wzdłuż osi Y. Na pierwszym, stosunkowo płaskim odcinku Grzbietu znajduje się poprzeczna zatoczka. Za nią stoją rude drzewa.

Początkowo oba samochody są ustawione wzdłuż X, przodami w prawo. Po obróceniu stoją przodami w stronę widza.

```text
                  GRZBIET
                     ↑ Y

       kamienie                  sadzonka

       [ LIMUZYNA → ]   [ KRĄŻOWNIK → ]
                      ?
                      P

                    kamera
```

Finał:

```text
       kamienie                  sadzonka

         [ L ]   [ P ]   [ O ]   [ K ]
           ↓       ↓       ↓       ↓

                    kamera
```

Kadź stoi nieco wyżej, z boku parkingu. Muszla przy jej stopie od początku jest ustawiona prostopadle do wielkich samochodów. To wizualna podpowiedź dla uważnego widza.

## Ujęcia

| Nazwa | Takty | Świat | Obiekty | Zdarzenie, uderzenia i części | Kamera | Światło |
|---|---:|---|---|---|---|---|
| `antenka` | 5 | grzbiet | limuzyna, krazownik, kadz, P | Odkrywamy wolne miejsce. 1–2 odjazd od rozwidlenia `limuzyna_drut`, 3.1 pojawia się druga maska, 4.1 w szczelinę wjeżdża nos P, 5.1 zatrzymanie. | Od makro do symetrycznego planu ogólnego | Jasne słońce z lewej, złoty kontur drutu |
| `przymiarka` | 6 | grzbiet | P, limuzyna, krazownik | P próbuje zmieścić się równolegle. 1–2 obrót całego pojazdu, 3.1 dojazd do Krążownika, 4.1 cofnięcie, 5.1 drugi koniec P wystaje poza szczelinę, 6.1 zatrzymanie. | Statyczna, lekko z góry, pełne trzy sylwetki | Jasny piasek pod ciemnymi pojazdami |
| `centymetr` | 6 | grzbiet | P, limuzyna, krazownik, kadz | P wykonuje coraz dokładniejsze manewry. 1.1 do przodu, 2.1 wstecz, 3.1 skręt, 4.1 ponowny dojazd, 5.1 wyprostowanie, 6.1 nieruchomy P nadal wystaje. `kadz_oko` zwraca się ku niemu. | Ten sam kadr, ciaśniejsza ogniskowa | Wyraźne cienie pod kołami |
| `malutka` | 5 | rownina | P, muszla, kadz, kamienie | P zauważa sposób parkowania Muszli. 1.1 P wycofuje się, 2.1 odsłania Muszlę, 3.1 `muszla_rog_l`, 4.1 `muszla_rog_r`, 5.1 P obraca się w kierunku, w którym stoi Muszla. | Niska, Muszla w centrum, P za nią | Kremowe tło i wyraźny bordowy akcent |
| `w_poprzek` | 7 | grzbiet | P, limuzyna, krazownik, kadz | P parkuje prostopadle. 1–2 szeroki łuk, 3.1 ustawienie tyłem do szczeliny, 4–5 cofanie, 6.1 przednie koło mija linię masek, 7.1 P stoi idealnie między samochodami. | Statyczna, dokładnie jak w `przymiarka` | Jasna droga, chłodne boki samochodów |
| `sasiedzi` | 7 | grzbiet | P, limuzyna, krazownik, sadzonka, kamienie | Samochody przyjmują nowy sposób parkowania. 1.1 Limuzyna wyjeżdża, 2–3 obraca się o 90°, 4.1 cofa na miejsce. 4.3 rusza Krążownik, 5–6 wykonuje większy łuk, 7.1 staje. Wszystkie `*_kolo_0–3` pracują podczas jazdy. | Szeroka, nieruchoma, nieco podwyższona | Dwa wyraźne pasy cienia między pojazdami |
| `wolne` | 7 | rownina | P, orzech, limuzyna, krazownik, kadz | W nowym miejscu parkuje Orzech. 1.1 zza Kadzi wystaje `orzech_galaz`, 2–3 wtacza się cała kula, 4.1 skręca, 5–6 wjeżdża między P a Krążownik, 7.1 `orzech_kula` przechyla się raz od hamowania. | Frontalna, widoczna cała powstająca czwórka | Rdzawa kula na mlecznym niebie |
| `rowniutko` | 5 | grzbiet | P, orzech, limuzyna, krazownik, kadz, muszla | Kadź sprawdza rząd. 1.1 `kadz_wieza` obraca się o 3°, 2.1 lekko krzywo stojący Orzech poprawia pozycję, 3.1 `kadz_wieza` wraca, 4–5 najazd na rozwidlenie antenki Limuzyny. | Od frontalnego tableau do makro | Identyczne jak w otwarciu |
| **Suma** | **48** | | | | | |

## Paleta

| Kolor | HEX | Zastosowanie |
|---|---|---|
| Morelowy piasek | `#D89558` | Droga i skarpa |
| Jasny błękit | `#87C9D4` | Horyzont |
| Rdzawa czerwień | `#A63D22` | Korony drzew |
| Butelkowa zieleń | `#244D49` | Limuzyna |
| Orzechowy brąz | `#80502A` | Główna puenta kolorystyczna |
| Wanilia | `#F3DDA9` | Najjaśniejsze krawędzie |

## Trzy kluczowe kadry

1. **Za długi.** Pędziwiatr stoi dokładnie pomiędzy dwoma samochodami, ale ukośnie. Jego przednie i tylne koło wystają po przeciwnych stronach linii parkingu.
2. **Olśnienie.** Na pierwszym planie malutka Muszla, za nią ogromny Pędziwiatr ustawiony dokładnie tak samo.
3. **Portret zbiorowy.** Cztery zupełnie różne przody pojazdów w równym rzędzie. Nad trzema niskimi dachami sterczy kulisty Orzech z gałęzią.

## Ryzyka techniczne

| Ryzyko | Rozwiązanie |
|---|---|
| Widz nie rozumie, dlaczego P się nie mieści | Zmierzyć rzeczywistą długość i szerokość P. Szczelina powinna być krótsza od jego długości o około 15%, ale szersza od szerokości o co najmniej 20%. |
| Obracające się samochody przecinają P | Najpierw wyjeżdżają z zatoczki w wolną przestrzeń przed kamerą. Obrót dopiero poza linią zaparkowanych pojazdów. |
| Grzbiet jest zbyt wąski na parking | Użyć płaskiego pierwszego planu i rozszerzyć poprzecznie cały świat, pozostawiając skalę pojazdów. |
| Zmiana kierunku samochodów psuje pętlę | Makro antenki realizować kamerą ustawioną względem lokalnego układu Limuzyny. Za drutem wyłącznie jednolite niebo. |
| Reakcja Kadzi jest niewidoczna | Jej oko umieścić na wysokości górnej jednej trzeciej kadru. Obrót wieży ograniczyć do 3°. |

**Dlaczego najłatwiejszy:** praktycznie cały film można zbudować z torów jazdy na jednej płaszczyźnie. Główny żart działa nawet na uproszczonych prostopadłościanach.
