# „O jedno koło” – scenariusz

Drugi film serii „Ślimak pędziwiatr”: 2 minuty, 48 taktów, 2880 klatek, 96 BPM, pętla.
Scenariusz napisał Codex (Astra). Zmiana przy zapisie: środek trasy prowadzi przez równinę, żeby wyścig był szybki.

## Historia
1. Pędziwiatr i Kocioł stają do wyścigu o wielki rdzawy puchar.
2. Po zaciętej walce Pędziwiatr wychodzi na prowadzenie.
3. Tuż przed metą Kocioł się psuje. Pędziwiatrowi brakuje do zwycięstwa jednego obrotu koła.
4. Pędziwiatr zatrzymuje się, cofa się za rywala i zaczyna go pchać.
5. Kocioł mija metę pierwszy, ale widownia kłania się temu, który przyjechał drugi.

Widz ma powiedzieć: „On specjalnie przegrał, żeby tamten mógł dojechać!”.

## Ujęcia
| Nr | Nazwa | Takty | Świat | Obiekty | Zdarzenie |
|---|---|---|---|---|---|
| 1 | puchar | 4 | przepaść | misa, kolyska, brama, kociol | Kamera odjeżdża od pucharu. Widać metę i dwóch zawodników. |
| 2 | start | 4 | przepaść | kociol, kolos, brama | Kolos trzy razy bierze zamach. Ręka opada, zawodnicy ruszają. |
| 3 | przewaga | 3 | równina | kociol, gitary, piechur | Kocioł wychodzi na prowadzenie. |
| 4 | poscig | 4 | równina | kociol, lutnie, nosiciel | Pędziwiatr dochodzi rywala i go wyprzedza. |
| 5 | zaciecie | 4 | przepaść | kociol, blaszak | Korba Kotła obraca się coraz krócej. Koła stają. |
| 6 | prawie | 5 | przepaść | kociol, kolyska, misa, zamiatacz | Pędziwiatr hamuje tuż przed linią. Daleko z tyłu stoi Kocioł. |
| 7 | wstecz | 5 | przepaść | kociol, kolyska, misa | Koło zaczyna się obracać wstecz. Pędziwiatr odjeżdża od pucharu. |
| 8 | za_nim | 4 | przepaść | kociol, nosiciel, blaszak | Pędziwiatr skręca na tor Kotła i staje za nim. |
| 9 | pchaj | 4 | przepaść | kociol, basetla, piechur | Pierwszy napór. Koło Kotła drga, potem ruszają razem. |
| 10 | meta | 4 | przepaść | kociol, kolyska, misa, zamiatacz | Kocioł mija linię pierwszy. Kamera się nie rusza. |
| 11 | uklon | 4 | przepaść | wszyscy | Widownia kłania się po kolei Pędziwiatrowi. |
| 12 | nagroda | 3 | przepaść | kociol, misa | Puchar stoi między nimi. Najazd na ornament, czyli pierwsza klatka. |

Zwrot jest w połowie: klatka 1441 (1:00).

## Zasady obrazu
- Do ujęcia 6 każdy ruch prowadzi w prawo. W ujęciu 7 bohater pierwszy raz jedzie w lewo.
- Kamera stoi zawsze po tej samej stronie toru. Pędziwiatr ma bliższy tor, Kocioł dalszy.
- Najważniejszy gest jest duży i na środku kadru. Zmiana następuje co najwyżej co cztery uderzenia.
- W jednym ujęciu porusza się tylko jedna grupa widzów. Podczas awarii i cofania widownia zamiera.
- Światło, niebo, mgła i ekspozycja są stałe. Nic nie pulsuje.

## Technika
- Start: x = -22,5. Meta: x = 22,5. Pomost ma 64 m, a `scroll` tam nie działa: poruszają się pojazdy. Na równinie porusza się grunt.
- `misa` w skali 0,28 jest pucharem. `kolyska` wisi co najmniej 9 m nad torem i wyznacza metę.
- `kociol` jedzie wzdłuż +x po obrocie o 116°. Koła `kociol_kolo_0–3` obracają się wokół lokalnej osi x. Promień to 0,4 m.
- Awaria: `kociol_korba` wykonuje obroty 360°, 240°, 120°, 60°, 15°, 0°.
- Kolos stoi w miejscu. Sygnał daje `kolos_ramie_p` i `kolos_przedramie_p`, a ukłon `kolos_tulow`.
- Instrumenty się kołyszą. Nikt nie gra palcami.
- Na próbę najpierw: `prawie`, `wstecz`, `meta`. Te trzy kadry muszą być zrozumiałe bez opisu.
