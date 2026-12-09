"""Haar cascade face detection."""

from __future__ import annotations

from pathlib import Path

import cv2
import numpy as np

DEFAULT_CASCADE_PATH = (
    Path(__file__).resolve().parent
    / "models"
    / "haarcascade_frontalface_default.xml"
)


def detect_faces(
    image: np.ndarray,
    scale_factor: float = 1.1,
    min_neighbors: int = 5,
    min_size: int = 30,
    cascade_path: str | Path | None = None,
) -> np.ndarray:
    """Return detected faces as an ``(N, 4)`` array of x, y, w, h boxes.

    ``scale_factor`` must be greater than 1, ``min_neighbors`` at least 0,
    and ``min_size`` positive. Raises ``ValueError`` for invalid input or
    ``RuntimeError`` when the cascade model cannot be loaded.
    """
    if image is None or image.size == 0:
        raise ValueError("image must not be empty")
    if scale_factor <= 1:
        raise ValueError("scale_factor must be greater than 1")
    if min_neighbors < 0:
        raise ValueError("min_neighbors must not be negative")
    if min_size <= 0:
        raise ValueError("min_size must be positive")

    path = Path(cascade_path) if cascade_path else DEFAULT_CASCADE_PATH
    classifier = cv2.CascadeClassifier(str(path))
    if classifier.empty():
        raise RuntimeError(f"could not load Haar cascade from {path}")

    if image.ndim == 3:
        grayscale = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    elif image.ndim == 2:
        grayscale = image
    else:
        raise ValueError("image must be a 2-D or 3-D array")

    faces = classifier.detectMultiScale(
        grayscale,
        scaleFactor=float(scale_factor),
        minNeighbors=int(min_neighbors),
        minSize=(int(min_size), int(min_size)),
    )
    return np.asarray(faces, dtype=int).reshape(-1, 4)


def draw_faces(
    image: np.ndarray,
    faces: np.ndarray,
    color=(0, 200, 0),
    thickness: int = 2,
) -> np.ndarray:
    """Return a copy of ``image`` with face boxes drawn.

    Grayscale input is promoted to BGR so the box color is visible.
    """
    if image is None or image.size == 0:
        raise ValueError("image must not be empty")
    if thickness < 1:
        raise ValueError("thickness must be at least 1")

    canvas = image.copy()
    if canvas.ndim == 2:
        canvas = cv2.cvtColor(canvas, cv2.COLOR_GRAY2BGR)

    for x, y, width, height in np.asarray(faces, dtype=int).reshape(-1, 4):
        cv2.rectangle(
            canvas,
            (int(x), int(y)),
            (int(x + width), int(y + height)),
            color,
            int(thickness),
        )
    return canvas
