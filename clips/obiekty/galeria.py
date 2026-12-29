# ABOUTME: Makes out/galeria.html: a static page with a thumbnail, the size and the moving parts of each object.
# ABOUTME: Usage: uv run python galeria.py. It reads the sheets of podglad.sh and needs no Blender.
import ast
from html import escape

import zaplecze

OUT = zaplecze.HERE / "out"
STYLE = """
body { margin: 2rem; background: #2a2724; color: #e6ddd0; font: 15px/1.45 sans-serif; }
h1, h2 { font-weight: 500; } h2 { margin-top: 2.5rem; border-bottom: 1px solid #5c5348; }
main { display: grid; grid-template-columns: repeat(auto-fill, minmax(260px, 1fr)); gap: 1.2rem; }
article { background: #37332e; border-radius: 6px; overflow: hidden; }
img { display: block; width: 100%; aspect-ratio: 1; object-fit: cover; object-position: left; }
.swiaty img { aspect-ratio: 16 / 9; } .swiaty { grid-template-columns: repeat(auto-fill, minmax(420px, 1fr)); }
div { padding: .7rem 1rem 1rem; } h3 { margin: 0; } p { margin: .4rem 0 0; }
code { font-size: 12px; color: #cdb78f; overflow-wrap: anywhere; } .none { padding: 5rem 1rem; text-align: center; }
"""


def facts(path):
    """PATTERN, SIZE and PARTS of an object, without its imports: they need Blender."""
    known = {}
    for node in ast.parse(path.read_text()).body:
        if isinstance(node, ast.Assign):
            try:
                exec(compile(ast.Module([node], []), str(path), "exec"), known)  # noqa: S102
            except NameError:
                continue  # a value that needs an import is not one of the three
    return known["PATTERN"], known["SIZE"], known["PARTS"]


def card(name, kind):
    pattern, size, parts = facts(zaplecze.HERE / kind / f"{name}.py")
    sheet = f"{name}/arkusz.png"
    picture = '<p class="none">brak arkusza</p>'
    if (OUT / sheet).exists():
        picture = (
            f'<a href="{sheet}"><img src="{sheet}" alt="{name}" loading="lazy"></a>'
        )
    size = " × ".join(f"{q:.2f}" for q in size)
    parts = ", ".join(parts) or "brak"
    return (
        f'<article id="{name}">{picture}<div><h3>{name}</h3><p>{escape(pattern)}</p>'
        f"<p>{size} m</p><p>Ruchome części: <code>{parts}</code></p></div></article>"
    )


def page():
    found = zaplecze.objects()
    rows = []
    for kind in zaplecze.KINDS:
        cards = [card(name, q) for name, q in found.items() if q == kind]
        if cards:
            rows.append(f'<h2>{kind}</h2><main class="{kind}">{"".join(cards)}</main>')
    return (
        '<!DOCTYPE html><html lang="pl"><meta charset="utf-8"><title>Biblioteka obiektów</title>'
        f"<style>{STYLE}</style><h1>Biblioteka obiektów: {len(found)}</h1>{''.join(rows)}</html>"
    )


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    (OUT / "galeria.html").write_text(page())
    print(OUT / "galeria.html")
