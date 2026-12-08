"""Image scaling."""

from __future__ import annotations

import cv2
import numpy as np

INTERPOLATION_FLAGS = {
    "nearest": cv2.INTER_NEAREST,
    "linear": cv2.INTER_LINEAR,
    "cubic": cv2.INTER_CUBIC,
}


def scale_image(
    image: np.ndarray,
    fx: float,
    fy: float,
    interpolation: str = "linear",
) -> np.ndarray:
    """Return ``image`` scaled by ``fx`` horizontally and ``fy`` vertically.

    ``interpolation`` is one of ``nearest``, ``linear``, or ``cubic``
    (case-insensitive). Raises ``ValueError`` for empty input,
    non-positive scale factors, or an unsupported interpolation.
    """
    if image is None or image.size == 0:
        raise ValueError("image must not be empty")
    if fx <= 0 or fy <= 0:
        raise ValueError("scale factors must be positive")

    key = interpolation.lower()
    if key not in INTERPOLATION_FLAGS:
        raise ValueError(f"unsupported interpolation: {interpolation!r}")

    return cv2.resize(
        image,
        dsize=None,
        fx=float(fx),
        fy=float(fy),
        interpolation=INTERPOLATION_FLAGS[key],
    )
