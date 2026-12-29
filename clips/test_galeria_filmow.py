# ABOUTME: Tests of the gallery of films: the best version of a film, its card and its picture.
# ABOUTME: Run with pytest; it makes very small films with ffmpeg.
import subprocess

import galeria_filmow as g

FILM = {"title": "Próba <1>", "about": "Opis", "folder": "klip/out", "files": "*.mp4"}


def make(path, width, height, seconds=1):
    path.parent.mkdir(parents=True, exist_ok=True)
    source = f"color=c=orange:s={width}x{height}:r=24:d={seconds}"
    subprocess.run(["ffmpeg", "-v", "error", "-f", "lavfi", "-i", source, path], check=True)  # fmt: skip


def test_film_without_file_waits(tmp_path):
    assert g.best(tmp_path, FILM) is None
    assert "jeszcze nie ma" in g.card(tmp_path, tmp_path / "out", FILM)


def test_largest_picture_wins_with_an_unfinished_file_beside(tmp_path):
    make(tmp_path / "klip/out/duzy.mp4", 192, 108)
    make(tmp_path / "klip/out/maly.mp4", 96, 54)
    (tmp_path / "klip/out/pisany.mp4").write_bytes(b"not a film yet")
    assert g.best(tmp_path, FILM)["path"].name == "duzy.mp4"


def test_page_has_link_and_picture(tmp_path):
    make(tmp_path / "klip/out/film.mp4", 96, 54, 2)
    page = g.write(tmp_path, [FILM])
    text = page.read_text()
    assert 'href="../klip/out/film.mp4"' in text
    assert "Próba &lt;1&gt;" in text and "0:02" in text and "wersja próbna" in text
    assert (page.parent / "miniatury/klip_out_film.jpg").stat().st_size > 0


def test_films_of_the_list_have_their_folders():
    for film in g.FILMS:
        assert (g.HERE / film["folder"].split("/")[0]).is_dir(), film["title"]
