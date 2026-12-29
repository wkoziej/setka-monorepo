# Ślimak pędziwiatr: pustkowie. Scenariusz

Uzgodnili go Claude i Astra (Codex, gpt-6.3-astra).

**Pomysł.** Bohater pędzi przez pustkowie. Każdy, kto się zatrzyma, jest potem wyżej od niego.
W finale pustkowie okazuje się muszlą na grzbiecie olbrzyma, który też jest w drodze.

**Trzy zasady obrazu.**

1. **Kto pędzi, zrasta się z maszyną.** Każdy następny jeździec ma mniej ciała i mniej spojrzenia:
   wiertacz, jajonosz, zakapturzony, hełm z oczami w środku, maszyna z dzbanami bez kierowcy.
2. **Niebo jest zegarem.** Księżyc, wielkie słońce, zaćmienie, znowu księżyc. To zastępuje pory roku.
3. **Czerwone czułki dziecka są jedynym czystym czerwonym kolorem.** Czerwone niebo jest zgaszone.

96 BPM, 24 kl./s, 1 takt = 60 klatek, razem 32 takty = 1920 klatek = 80 s. Film się zapętla.

| Takty | Ujęcie | Akcja | Wzór |
|---|---|---|---|
| 0–2 | `okno` | Okrągłe okno w ramie z korzeni. Za nim noc, pustynia i księżyc. Kamera wchodzi przez okno, księżyc rośnie. | 13 |
| 2–5 | `swiatynia` | Cięcie z księżyca na słońce tej samej wielkości. Ruina na kamiennym kopcu, na dachu jedna muszla. Jeździec mija ją i nie patrzy. | 12, 5 |
| 5–7 | `jazda` | Jeździec z bliska. Koła, kurz, drżące rogi. Pustka się nie zmienia. | 5 |
| 7–11 | `wyscig` | Wyprzedza go wiertacz, potem jajonosz. W ostatnim takcie jajo spada z motocykla. Nikt nie staje. | 10, 7, 4 |
| 11–16 | `jajo` | Jajo toczy się i staje. Jeździec przejeżdża obok. Skorupa pęka, w rytm wystrzelają trzy czerwone czułki. Dziecko rusza za jeźdźcem, hamuje, zawraca ku ruinie. | 1, 7 |
| 16–19 | `morze` | Droga nad morzem, zaćmienie, ptaki. Zakapturzony jedzie obok i patrzy tylko na koło. Jeździec podnosi wzrok ku ptakom, waha się i wraca wzrokiem do drogi. | 11, 6 |
| 19–22 | `korowod` | Obok jedzie hełm, z którego patrzą oczy, i maszyna z dzbanami, której nikt nie prowadzi. W hełmie jest takie samo oko, jakie ma jeździec: widzi, kim będzie. | 8, 9 |
| 22–26 | `szron` | Noc, ta sama ruina. Stoją przy niej puste motocykle. Na dachu urósł stos muszli, a najwyżej siedzi dorosłe dziecko i patrzy w dół. Jeździec patrzy w górę, ale nie zwalnia. Kadr jest taki sam jak w `swiatynia`, potem kamera zbliża się do dziecka. | 12, 2, 13 |
| 26–29,5 | `odjazd` | Jedno ujęcie: jeździec i ruina z bliska, kamera się cofa, droga jest zwojem muszli, muszla leży na olbrzymie. | 3, 2 |
| 29,5–32 | `powrot` | Olbrzym sunie za oknem z korzeni. Kamera cofa się do środka. Olbrzym znika, zostaje księżyc: pierwszy kadr filmu. | 13, 3 |

**Kto patrzy przez okno?** Film nie odpowiada wprost. Okno jest wejściem do pustej muszli:
ktoś, kto się zatrzymał, ogląda pędzących.

**Pętla.** Ostatnia klatka `powrot` prowadzi w pierwszą klatkę `okno`: ta sama kamera, okno i księżyc.

**Ruch.** Jeździec ma w całym filmie tę samą prędkość (6 m/s). Zmienia się tylko świat i jego spojrzenie.

## Praca z filmem

| Polecenie | Działanie |
|---|---|
| `./render.sh film` | Renderuje całość do `out/film.mp4`. Po przerwaniu liczy dalej od brakujących klatek. |
| `./render.sh proba --scale 25 --samples 6` | Mała wersja próbna. |
| `./podglad.sh "morze szron" --engine BLENDER_EEVEE --scale 50 --samples 16` | Buduje sceny `out/<ujęcie>.blend` i po jednej klatce. |
| `./pokaz.sh morze` | Otwiera scenę w oknie Blendera i odtwarza ją. |

Po zmianie ujęcia usuń jego klatki z `out/film/`, bo render pomija gotowe pliki.
Liczby początkowe i końcowe klatek są w `plan.py` (`SPANS`).
