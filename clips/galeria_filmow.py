# ABOUTME: Makes out/filmy.html: a static page with a player, a link and the state of each film.
# ABOUTME: Usage: uv run python galeria_filmow.py. The render scripts start it after each finished film.
import json
import subprocess
from datetime import datetime
from html import escape
from pathlib import Path

HERE = Path(__file__).resolve().parent
FILMS = [  # the last one is the first on the page; files: all versions of the film
    {
        "title": "Ślimak pędziwiatr: pustkowie",
        "about": "Pędziwiatr pędzi przez pustkowie, które okazuje się muszlą na grzbiecie olbrzyma.",
        "folder": "slimak-pustkowie/out",
        "files": "*.mp4",
    },
    {
        "title": "Okulary",
        "about": "Świat odbity w szkłach okularów.",
        "folder": "slimak-odbicia/out",
        "files": "*/okulary.mp4",
    },
    {
        "title": "Nadajnik",
        "about": "Podróż sygnału od nadajnika do odbiornika.",
        "folder": "slimak-odbicia/out",
        "files": "*/nadajnik.mp4",
    },
    {
        "title": "Jeździec na głowie",
        "about": "Jeździec wędruje po ogromnej głowie.",
        "folder": "slimak-odbicia/out",
        "files": "*/jezdziec.mp4",
    },
    {
        "title": "Kto zgasił noc?",
        "about": "Lampiarz budzi świat światłem, a potem oddaje dziecku noc, żeby mogło zasnąć.",
        "folder": "kto-zgasil-noc/out",
        "files": "*/film.mp4",
    },
    {
        "title": "O jedno koło",
        "about": "Pędziwiatr zawraca tuż przed metą, żeby przepchnąć przez nią zepsutego rywala.",
        "folder": "o-jedno-kolo/out",
        "files": "*/film.mp4",
    },
    {
        "title": "Na cztery",
        "about": "Orkiestra gra na raz, dwa, trzy. Na cztery ktoś musi przejechać.",
        "folder": "na-cztery/out",
        "files": "*/film.mp4",
    },
    {
        "title": "Strach ma wielki nos",
        "about": "Ogromny latający świder boi się małej muszli.",
        "folder": "strach-ma-wielki-nos/out",
        "files": "*/film.mp4",
    },
    {
        "title": "Pan pierwszy",
        "about": "Dwaj zbyt uprzejmi kierowcy ustępują sobie zawsze w tę samą stronę.",
        "folder": "pan-pierwszy/out",
        "files": "*/film.mp4",
    },
    {
        "title": "Prosto do misy",
        "about": "Kocioł rzuca kamieniami do misy, a Pędziwiatr pomaga mu głową.",
        "folder": "prosto-do-misy/out",
        "files": "*/film.mp4",
    },
    {
        "title": "Jeszcze troszeczkę",
        "about": "Ślimak odkrywa, że szczotka w myjni łaskocze.",
        "folder": "jeszcze-troszeczke/out",
        "files": "*/film.mp4",
    },
    {
        "title": "Ile to ma głów?",
        "about": "Leśny potwór z trzema głowami okazuje się kolejką za małą muszlą.",
        "folder": "ile-to-ma-glow/out",
        "files": "*/film.mp4",
    },
    {
        "title": "Jeszcze jeden się zmieści",
        "about": "Pędziwiatr parkuje w poprzek, a sąsiedzi robią miejsce dla Orzecha.",
        "folder": "jeszcze-jeden/out",
        "files": "*/film.mp4",
    },
    {
        "title": "Na zdrowie!",
        "about": "Pędziwiatr wozi kwiat samotnej Czaszce, a ona ma alergię.",
        "folder": "na-zdrowie/out",
        "files": "*/film.mp4",
    },
    {
        "title": "Zdarta płyta",
        "about": "Pędziwiatr naprawia wielki gramofon i sam zostaje płytą.",
        "folder": "zdarta-plyta/out",
        "files": "*/film.mp4",
    },
    {
        "title": "W chowanego",
        "about": "Pędziwiatr buduje kryjówkę na oczach dziecka, które go szuka.",
        "folder": "w-chowanego/out",
        "files": "*/film.mp4",
    },
    {
        "title": "Domino",
        "about": "Cztery ogromne kostki nie chcą się przewrócić. Przewraca się ktoś inny.",
        "folder": "domino/out",
        "files": "*/film.mp4",
    },
    {
        "title": "Jeszcze kawałek",
        "about": "Ciężki Pędziwiatr i małe dziecko szukają równowagi na huśtawce.",
        "folder": "jeszcze-kawalek/out",
        "files": "*/film.mp4",
    },
    {
        "title": "Najdłuższy krok",
        "about": "Olbrzym nie kończy kroku, żeby ktoś mały mógł przeczekać ulewę.",
        "folder": "najdluzszy-krok/out",
        "files": "[!a]*/film.mp4",  # without the "animatik" versions
    },
    {
        "title": "Źrenica",
        "about": "Czaszka wysoka jak góra patrzy na Pędziwiatra. Potem role się odwracają.",
        "folder": "zrenica/out",
        "files": "[!a]*/film.mp4",  # without the "animatik" versions
    },
    {
        "title": "Ogrodnik",
        "about": "Olbrzym na czterech miotłach uważa, żeby nie zdeptać małych kwiatów.",
        "folder": "ogrodnik/out",
        "files": "[!a]*/film.mp4",  # without the "animatik" versions
    },
    {
        "title": "Zgubiona gwiazda",
        "about": "Światełko spada z lampy na wielki bęben. Wraca na miejsce i odkrywa, że spadanie jest zabawą.",
        "folder": "zgubiona-gwiazda/out",
        "files": "[!a]*/film.mp4",  # without the "animatik" versions
    },
    {
        "title": "W tę samą stronę",
        "about": "Stwór z wiertłem na nosie jest pewny, że to on zatrzymał trąbę powietrzną.",
        "folder": "w-te-sama-strone/out",
        "files": "[!a]*/film.mp4",  # without the "animatik" versions
    },
    {
        "title": "Na barana",
        "about": "Mały jeździec na wielkim nosicielu próbuje zwrócić uwagę jeszcze większego olbrzyma.",
        "folder": "na-barana/out",
        "files": "[!a]*/film.mp4",  # without the "animatik" versions
    },
    {
        "title": "Dyrygent",
        "about": "Blaszany olbrzym uspokaja rozkołysane lampy. Potem to one prowadzą jego.",
        "folder": "dyrygent/out",
        "files": "[!a]*/film.mp4",  # without the "animatik" versions
    },
    {
        "title": "Przejście dla pieszych",
        "about": "Kolos chce przekroczyć szosę, ale najpierw przepuszcza małe kotły.",
        "folder": "przejscie/out",
        "files": "[!a]*/film.mp4",  # without the "animatik" versions
    },
    {
        "title": "Pod wiatr",
        "about": "Pędziwiatr jedzie pod wiatr w osłonie wielkiej skały i liczy, że rozpęd wystarczy.",
        "folder": "pod-wiatr/out",
        "files": "[!a]*/film.mp4",  # without the "animatik" versions
    },
    {
        "title": "Kropla",
        "about": "Stwór z rozgrzanym wiertłem czeka na jedną kroplę z ogromnej misy.",
        "folder": "kropla/out",
        "files": "[!a]*/film.mp4",  # without the "animatik" versions
    },
    {
        "title": "Pobudka",
        "about": "Olbrzym i uśpiona twierdza rozmawiają gestami i światłem okien.",
        "folder": "pobudka/out",
        "files": "[!a]*/film.mp4",  # without the "animatik" versions
    },
    {
        "title": "Czerwona nić",
        "about": "Nić jeźdźca zaczepia się o dłoń kolosa. Jeździec wraca, chociaż nic nie zgubił.",
        "folder": "czerwona-nic/out",
        "files": "[!a]*/film.mp4",  # without the "animatik" versions
    },
    {
        "title": "Do widzenia",
        "about": "Pędziwiatr spotyka spojrzenie ogromnej czaszki i wraca, żeby się pożegnać.",
        "folder": "do-widzenia/out",
        "files": "[!a]*/film.mp4",  # without the "animatik" versions
    },
]
STYLE = """
body { margin: 2rem; background: #2a2724; color: #e6ddd0; font: 16px/1.5 sans-serif; }
h1, h2 { font-weight: 500; } h2 { margin: 0; font-size: 1.25rem; } p { margin: .4rem 0 0; } a { color: #e9a64c; }
main { display: grid; grid-template-columns: repeat(auto-fill, minmax(min(100%, 440px), 1fr)); gap: 1.4rem; }
article { background: #37332e; border-radius: 6px; overflow: hidden; }
video, .none { display: block; width: 100%; aspect-ratio: 16 / 9; background: #1b1917; }
.none { display: grid; place-items: center; color: #a89b88; } div { padding: .8rem 1rem 1.1rem; }
"""


def facts(path):
    """Size, length and date of a film; None when the file is not a finished film."""
    ask = ["ffprobe", "-v", "error", "-select_streams", "v:0", "-of", "json"]
    ask += ["-show_entries", "stream=width,height:format=duration", path]
    answer = subprocess.run(ask, capture_output=True, text=True, check=False)
    if answer.returncode:
        return None
    known = json.loads(answer.stdout)
    return {
        "path": path,
        "height": known["streams"][0]["height"],
        "width": known["streams"][0]["width"],
        "seconds": float(known["format"]["duration"]),
        "time": path.stat().st_mtime,
    }


def best(root, film):
    """The largest version of the film, and the newest one of that size."""
    found = [facts(q) for q in (root / film["folder"]).glob(film["files"])]
    return max(
        filter(None, found), key=lambda q: (q["height"], q["time"]), default=None
    )


def card(root, out, film):
    text = f"<h2>{escape(film['title'])}</h2><p>{escape(film['about'])}</p>"
    known = best(root, film)
    if not known:
        return f'<article><p class="none">Filmu jeszcze nie ma</p><div>{text}</div></article>'
    where = known["path"].relative_to(root)
    picture = out / "miniatury" / ("_".join(where.with_suffix("").parts) + ".jpg")
    picture.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(
        ["ffmpeg", "-v", "error", "-y", "-ss", str(known["seconds"] / 2), "-i", known["path"],
         "-frames:v", "1", "-vf", "scale=960:-2", picture],
        check=True,
    )  # fmt: skip
    state = "gotowy" if known["height"] >= 1080 else "wersja próbna"
    length = "{}:{:02}".format(*divmod(round(known["seconds"]), 60))
    date = datetime.fromtimestamp(known["time"]).strftime("%d.%m.%Y %H:%M")
    return (
        f'<article><video controls preload="none" poster="miniatury/{picture.name}" src="../{where}"></video>'
        f"<div>{text}<p>{state} · {known['width']}×{known['height']} · {length} · {date}</p>"
        f'<p><a href="../{where}">Otwórz film</a></p></div></article>'
    )


def write(root=HERE, films=FILMS):
    out = root / "out"
    out.mkdir(exist_ok=True)
    cards = "".join(card(root, out, film) for film in reversed(films))
    page = out / "filmy.html"
    page.write_text(
        '<!DOCTYPE html><html lang="pl"><meta charset="utf-8"><title>Filmy</title>'
        '<meta name="viewport" content="width=device-width">'
        f"<style>{STYLE}</style><h1>Filmy</h1><main>{cards}</main></html>"
    )
    return page


if __name__ == "__main__":
    print(write())
