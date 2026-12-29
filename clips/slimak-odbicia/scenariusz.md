# Ślimak pędziwiatr: trzy alternatywne klipy

Każdy klip ma 32 takty (96 BPM, 24 kl./s, 1920 klatek, 80 s) i jest pętlą.
Wzory: obrazy 14–22. Z „Pustkowia” pochodzą postacie, pojazdy, światło i malarska faktura.
Długości ujęć zapisuje `filmy.py`. Ten opis i `filmy.py` muszą się zgadzać.

## 1. Okulary: podróż w głąb odbić
Jedno ujęcie bez cięć. Kamera wjeżdża w szkło, a odbicie staje się następnym światem.
Pędziwiatr jedzie po oprawkach i prowadzi wzrok widza. Twarze są nieruchome.

| Świat | Wzór | Takty | Co widać |
|---|---|---|---|
| twarz | 14 | 0–7 | Kosmos. Ogromna pomarańczowa twarz jak planeta, jedna szeroka szyba. |
| deszcz | 15 | 7–13 | Rdzawa wieża. Głowa w drucianych okularach patrzy w ukośny deszcz kul. |
| koral | 16 | 13–19 | Czerwony koral tworzy pierścień wokół błękitnej dziury w niebie. W środku popękana głowa. |
| helm | 17 | 19–25 | Hełm wisi nad mgłą, łańcuch zwisa w pustkę. Za szybą brodata twarz w czarnych okularach. |
| maszyna | 19 | 25–32 | Kula z twarzą i dziesiątkami prętów. W wizjerze czeka pierwsza twarz. |

## 2. Nadajnik: wędrówka sygnału
Dziecko z czerwonymi czułkami wysyła wiadomość: dwa krótkie błyski i jeden długi.
Czerwone światło oznacza tylko wiadomość.

| Ujęcie | Wzór | Takty | Co się dzieje |
|---|---|---|---|
| rampa | 21 | 0–4 | Zmierzch. Dziecko siedzi na szczycie rampy obok uchwytu. Pędziwiatr czeka na dole. |
| uchwyt | 21 | 4–7 | Dziecko skacze na uchwyt. Uchwyt opada, narzędzia zapalają się rzędami. |
| kabel | 21 | 7–11 | Wiadomość biegnie kablem. Pędziwiatr jedzie obok i zostaje w tyle. |
| twierdza | 20 | 11–17 | Wiadomość wchodzi kablem do latającej twierdzy. Okna zapalają się, z iglicy wychodzą czerwone fale. |
| piramida | 22 | 17–24 | Czarna i żółta kula spotykają się za słupem. Pierścień wypuszcza kolce i podaje wiadomość dalej. |
| odbiornik | 19 | 24–29 | Najpierw cały takt ciszy. Pręty łapią wiadomość, w wizjerze widać czułki dziecka. |
| cisza | 21 | 29–32 | Uchwyt wraca do góry, światła gasną. Kadr jest taki sam jak pierwszy. |

## 3. Jeździec na głowie
Najwolniejszy podróżny ma jeszcze siłę zabrać tych, którzy się ścigali.

| Ujęcie | Wzór | Takty | Co się dzieje |
|---|---|---|---|
| wzgorze | 18 | 0–4 | Z zielonej mgły wynurza się głowa. Na niej siedzi jeździec z kolcami. |
| wedrowka | 18 | 4–9 | Głowa płynie wolno przez wieczorną równinę. |
| wyscig | 18 | 9–14 | Wiertacz, Pędziwiatr, jajonosz i zakapturzony wyprzedzają głowę. |
| oddech | 18 | 14–18 | Zbliżenie maski. Jeden oddech trwa dwa takty. |
| cien | 18, 20 | 18–23 | Głowa przepływa pod latającą twierdzą. Obok stoją porzucone pojazdy. |
| ratunek | 18 | 23–28 | Trójkołowiec Pędziwiatra psuje się. Jeździec opuszcza długi kolec jak linę i podnosi go. |
| razem | 18 | 28–32 | Wszyscy jadą na głowie. Głowa tonie we mgle. Kadr jest taki sam jak pierwszy. |

## Polecenia
- Trzy filmy w Full HD: `./render.sh`. Wynik: `out/film/<film>.mp4`.
- Jeden film w małej próbie: `./render.sh nadajnik proba --scale 25 --samples 6`.
- Zatrzymany render: uruchom to samo polecenie. Gotowe klatki zostają.
- Testy: `uv run --with opencv-python-headless python -m pytest`.
