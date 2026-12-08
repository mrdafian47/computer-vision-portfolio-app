"""Contrast Limited Adaptive Histogram Equalization (CLAHE)."""

from __future__ import annotations

import cv2
import numpy as np


def apply_clahe(
    image: np.ndarray,
    clip_limit: float = 2.0,
    tile_grid_size: int = 8,
) -> np.ndarray:
    """Return ``image`` enhanced with CLAHE.

    Color images are converted to LAB and only the luminance channel is
    equalized, then converted back to BGR. Grayscale (2-D) input is
    equalized directly and returned as a 2-D array. Raises ``ValueError``
    for empty input or non-positive parameters.
    """
    if image is None or image.size == 0:
        raise ValueError("image must not be empty")
    if clip_limit <= 0:
        raise ValueError("clip_limit must be positive")
    if tile_grid_size <= 0:
        raise ValueError("tile_grid_size must be positive")

    clahe = cv2.createCLAHE(
        clipLimit=float(clip_limit),
        tileGridSize=(int(tile_grid_size), int(tile_grid_size)),
    )

    if image.ndim == 2:
        return clahe.apply(image)

    lab = cv2.cvtColor(image, cv2.COLOR_BGR2LAB)
    lightness, a_channel, b_channel = cv2.split(lab)
    lightness = clahe.apply(lightness)
    return cv2.cvtColor(
        cv2.merge((lightness, a_channel, b_channel)),
        cv2.COLOR_LAB2BGR,
    )
