# ABOUTME: Checks the pictures of a film: loop, jumps inside the shots, brightness. Makes a sheet with a row for each shot.
# ABOUTME: Usage: uv run --no-project --with opencv-python-headless --with numpy python sprawdz_klatki.py <film folder> <name in out/> <sheet.png>
import importlib
import sys
from pathlib import Path

import cv2
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rozklad

film, name, sheet = Path(sys.argv[1]).resolve(), sys.argv[2], sys.argv[3]
sys.path.insert(0, str(film))
shots = importlib.import_module("fabula").SHOTS
folder = film / "out" / name / "kadry"
total = rozklad.frames(shots)
small = [
    cv2.GaussianBlur(cv2.imread(str(folder / f"{i:04}.png")), (0, 0), 2).astype(
        np.float32
    )
    for i in range(1, total + 1)
]
diff = [
    float(np.abs(a - b).mean())
    for a, b in zip(small, small[1:] + small[:1], strict=True)
]
print(f"{film.name}: {total} pictures, loop {diff[-1]:.2f}")
rows = []
for shot, (a, b) in rozklad.spans(shots).items():
    q = np.array(diff[a - 1 : b - 1])
    middle = np.median(q)
    odd = [
        (int(i) + 2, round(float(q[i]), 2))
        for i in np.argsort(-q)[:3]
        if q[i] > 3 * middle + 0.4
    ]
    light = [round(float(small[i - 1].mean())) for i in (a, (a + b) // 2, b)]
    print(f"{shot:16} median {middle:.2f} max {q.max():.2f} light {light} jumps {odd}")
    row = []
    for i in np.linspace(a, b, 7).round().astype(int):
        picture = cv2.resize(cv2.imread(str(folder / f"{i:04}.png")), (320, 180))
        cv2.putText(
            picture, f"{shot} {i - a + 1}", (5, 174), 0, 0.42, (255, 255, 255), 1
        )
        row.append(picture)
    rows.append(np.hstack(row))
cv2.imwrite(sheet, np.vstack(rows))
