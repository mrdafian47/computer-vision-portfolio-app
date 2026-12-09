"""Morphological operations."""

from __future__ import annotations

import cv2
import numpy as np

OPERATIONS = {
    "erode": cv2.MORPH_ERODE,
    "dilate": cv2.MORPH_DILATE,
    "open": cv2.MORPH_OPEN,
    "close": cv2.MORPH_CLOSE,
}

KERNEL_SHAPES = {
    "rectangle": cv2.MORPH_RECT,
    "ellipse": cv2.MORPH_ELLIPSE,
    "cross": cv2.MORPH_CROSS,
}


def apply_morphology(
    image: np.ndarray,
    operation: str = "open",
    kernel_shape: str = "rectangle",
    kernel_size: int = 5,
    iterations: int = 1,
) -> np.ndarray:
    """Return ``image`` after a morphological operation.

    ``operation`` is one of ``erode``, ``dilate``, ``open``, or ``close``;
    ``kernel_shape`` is one of ``rectangle``, ``ellipse``, or ``cross``
    (both case-insensitive). ``kernel_size`` must be a positive odd
    integer and ``iterations`` at least 1. Raises ``ValueError`` for
    invalid input.
    """
    if image is None or image.size == 0:
        raise ValueError("image must not be empty")
    if kernel_size <= 0 or kernel_size % 2 == 0:
        raise ValueError("kernel_size must be a positive odd integer")
    if iterations < 1:
        raise ValueError("iterations must be at least 1")

    operation_key = operation.lower()
    if operation_key not in OPERATIONS:
        raise ValueError(f"unsupported operation: {operation!r}")

    shape_key = kernel_shape.lower()
    if shape_key not in KERNEL_SHAPES:
        raise ValueError(f"unsupported kernel shape: {kernel_shape!r}")

    kernel = cv2.getStructuringElement(
        KERNEL_SHAPES[shape_key],
        (int(kernel_size), int(kernel_size)),
    )
    return cv2.morphologyEx(
        image,
        OPERATIONS[operation_key],
        kernel,
        iterations=int(iterations),
    )
