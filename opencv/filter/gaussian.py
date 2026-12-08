"""Gaussian filtering."""

from __future__ import annotations

import cv2
import numpy as np


def gaussian_blur(
    image: np.ndarray,
    kernel_size: int,
    sigma: float = 0.0,
) -> np.ndarray:
    """Return ``image`` smoothed with a Gaussian kernel.

    ``kernel_size`` must be a positive odd integer. ``sigma`` is the
    standard deviation; ``0`` lets OpenCV derive it from the kernel size.
    Raises ``ValueError`` for empty input, an invalid kernel, or a
    negative sigma.
    """
    if image is None or image.size == 0:
        raise ValueError("image must not be empty")
    if kernel_size <= 0 or kernel_size % 2 == 0:
        raise ValueError("kernel_size must be a positive odd integer")
    if sigma < 0:
        raise ValueError("sigma must not be negative")

    return cv2.GaussianBlur(
        image,
        (int(kernel_size), int(kernel_size)),
        sigmaX=float(sigma),
    )
