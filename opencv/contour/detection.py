"""Contour detection and drawing."""

from __future__ import annotations

import cv2
import numpy as np

RETRIEVAL_MODES = {
    "external": cv2.RETR_EXTERNAL,
    "list": cv2.RETR_LIST,
    "tree": cv2.RETR_TREE,
}


def detect_contours(
    image: np.ndarray,
    threshold: int = 127,
    retrieval: str = "external",
    min_area: float = 0,
):
    """Return contours found in the thresholded image.

    Color input is converted to grayscale and binarized with a fixed
    threshold. ``retrieval`` is one of ``external``, ``list``, or ``tree``
    (case-insensitive) and contours smaller than ``min_area`` are
    dropped. Raises ``ValueError`` for invalid input.
    """
    if image is None or image.size == 0:
        raise ValueError("image must not be empty")
    if threshold < 0 or threshold > 255:
        raise ValueError("threshold must be between 0 and 255")
    if min_area < 0:
        raise ValueError("min_area must not be negative")

    retrieval_key = retrieval.lower()
    if retrieval_key not in RETRIEVAL_MODES:
        raise ValueError(f"unsupported retrieval mode: {retrieval!r}")

    if image.ndim == 3:
        grayscale = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    elif image.ndim == 2:
        grayscale = image
    else:
        raise ValueError("image must be a 2-D or 3-D array")

    _, binary = cv2.threshold(grayscale, int(threshold), 255, cv2.THRESH_BINARY)
    contours, _ = cv2.findContours(
        binary,
        RETRIEVAL_MODES[retrieval_key],
        cv2.CHAIN_APPROX_SIMPLE,
    )
    return [contour for contour in contours if cv2.contourArea(contour) >= min_area]


def draw_contours(
    image: np.ndarray,
    contours,
    color=(0, 200, 0),
    thickness: int = 2,
) -> np.ndarray:
    """Return a copy of ``image`` with ``contours`` drawn on it.

    Grayscale input is promoted to BGR so the outline color is visible.
    """
    if image is None or image.size == 0:
        raise ValueError("image must not be empty")
    if thickness < 1:
        raise ValueError("thickness must be at least 1")

    canvas = image.copy()
    if canvas.ndim == 2:
        canvas = cv2.cvtColor(canvas, cv2.COLOR_GRAY2BGR)

    cv2.drawContours(canvas, list(contours), -1, color, int(thickness))
    return canvas
