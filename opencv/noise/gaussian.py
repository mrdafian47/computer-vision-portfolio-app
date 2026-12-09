"""Gaussian noise."""

from __future__ import annotations

import numpy as np


def add_gaussian_noise(
    image: np.ndarray,
    mean: float = 0.0,
    sigma: float = 25.0,
    seed: int | None = None,
) -> np.ndarray:
    """Return ``image`` with Gaussian noise added.

    ``mean`` shifts the noise distribution and ``sigma`` controls its
    spread. The optional ``seed`` makes the result reproducible (used by
    tests). Output is clipped to ``uint8``. Raises ``ValueError`` for
    empty input or a negative sigma.
    """
    if image is None or image.size == 0:
        raise ValueError("image must not be empty")
    if sigma < 0:
        raise ValueError("sigma must not be negative")

    rng = np.random.default_rng(seed)
    noise = rng.normal(loc=float(mean), scale=float(sigma), size=image.shape)
    noisy = image.astype(np.float32) + noise
    return np.clip(noisy, 0, 255).astype(np.uint8)
