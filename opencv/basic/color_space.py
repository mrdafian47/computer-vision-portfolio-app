"""Color space conversion."""

from __future__ import annotations

import cv2
import numpy as np

CONVERSIONS = {
    "grayscale": cv2.COLOR_BGR2GRAY,
    "rgb": cv2.COLOR_BGR2RGB,
    "hsv": cv2.COLOR_BGR2HSV,
    "lab": cv2.COLOR_BGR2LAB,
}


def convert_color_space(image: np.ndarray, target: str) -> np.ndarray:
    """Convert a BGR image to ``target`` color space.

    Supported targets are ``grayscale``, ``rgb``, ``hsv``, and ``lab``
    (case-insensitive). Grayscale returns a 2-D array; the other targets
    return three-channel arrays. Raises ``ValueError`` for empty input or
    an unsupported target.
    """
    if image is None or image.size == 0:
        raise ValueError("image must not be empty")

    key = target.lower()
    if key not in CONVERSIONS:
        raise ValueError(f"unsupported color space: {target!r}")

    return cv2.cvtColor(image, CONVERSIONS[key])
