"""Image resizing."""

from __future__ import annotations

import cv2
import numpy as np

INTERPOLATION_FLAGS = {
    "nearest": cv2.INTER_NEAREST,
    "linear": cv2.INTER_LINEAR,
    "area": cv2.INTER_AREA,
    "cubic": cv2.INTER_CUBIC,
}


def resize_image(
    image: np.ndarray,
    width: int,
    height: int,
    interpolation: str = "linear",
) -> np.ndarray:
    """Return ``image`` resized to ``width`` x ``height``.

    ``interpolation`` is one of ``nearest``, ``linear``, ``area``, or
    ``cubic`` (case-insensitive). Raises ``ValueError`` for empty input,
    non-positive dimensions, or an unsupported interpolation.
    """
    if image is None or image.size == 0:
        raise ValueError("image must not be empty")
    if width <= 0 or height <= 0:
        raise ValueError("width and height must be positive")

    key = interpolation.lower()
    if key not in INTERPOLATION_FLAGS:
        raise ValueError(f"unsupported interpolation: {interpolation!r}")

    return cv2.resize(
        image,
        (int(width), int(height)),
        interpolation=INTERPOLATION_FLAGS[key],
    )
