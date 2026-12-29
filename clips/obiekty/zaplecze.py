# ABOUTME: Opens the way to all modules: the folders of the library and the tools of the two film folders.
# ABOUTME: A film adds clips/obiekty to sys.path, imports zaplecze and then an object by its name alone.
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
CLIPS = HERE.parent
KINDS = (
    "postacie",
    "glowy",
    "lampy",
    "przyroda",
    "budowle",
    "instrumenty",
    "maszyny",
    "swiaty",
)
PATHS = [HERE / q for q in (*KINDS, "narzedzia")]
PATHS += [CLIPS / q for q in ("slimak-odbicia", "slimak-pustkowie")]
for folder in PATHS:
    if str(folder) not in sys.path:
        sys.path.append(str(folder))


def objects():
    """All objects and worlds of the library: {name: folder}."""
    return {q.stem: kind for kind in KINDS for q in sorted((HERE / kind).glob("*.py"))}
