"""Grayscale histogram calculation and visualization."""

from __future__ import annotations

import cv2
import numpy as np

CHART_WIDTH = 640
CHART_HEIGHT = 400

_PLOT_LEFT = 48
_PLOT_RIGHT = 16
_PLOT_TOP = 24
_PLOT_BOTTOM = 48

_BAR_COLOR = (51, 65, 85)  # slate-700 in BGR
_AXIS_COLOR = (148, 163, 184)  # slate-400 in BGR
_TEXT_COLOR = (71, 85, 105)  # slate-600 in BGR


def compute_grayscale_histogram(image: np.ndarray, bins: int = 256) -> np.ndarray:
    """Return grayscale intensity counts for ``image``.

    Color input is converted to grayscale first. ``bins`` must be between
    1 and 256. Raises ``ValueError`` for empty input or invalid bins.
    """
    if image is None or image.size == 0:
        raise ValueError("image must not be empty")
    if bins <= 0 or bins > 256:
        raise ValueError("bins must be between 1 and 256")

    if image.ndim == 3:
        grayscale = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    elif image.ndim == 2:
        grayscale = image
    else:
        raise ValueError("image must be a 2-D or 3-D array")

    counts = cv2.calcHist([grayscale], [0], None, [int(bins)], [0, 256])
    return counts.flatten()


def render_grayscale_histogram(
    image: np.ndarray,
    bins: int = 256,
    width: int = CHART_WIDTH,
    height: int = CHART_HEIGHT,
) -> np.ndarray:
    """Draw a grayscale histogram as a BGR bar chart.

    The X axis is pixel intensity (0-255) and the Y axis is frequency.
    Returns a ``uint8`` BGR image of ``height`` x ``width``.
    """
    if width < 100 or height < 100:
        raise ValueError("chart width and height must be at least 100")

    counts = compute_grayscale_histogram(image, bins)
    canvas = np.full((height, width, 3), 255, dtype=np.uint8)

    plot_width = width - _PLOT_LEFT - _PLOT_RIGHT
    plot_height = height - _PLOT_TOP - _PLOT_BOTTOM
    baseline = _PLOT_TOP + plot_height
    max_count = float(counts.max()) if counts.size else 0.0

    # Light horizontal grid lines at 25%, 50%, 75%.
    for fraction in (0.25, 0.5, 0.75):
        y = baseline - int(plot_height * fraction)
        cv2.line(
            canvas,
            (_PLOT_LEFT, y),
            (_PLOT_LEFT + plot_width, y),
            (226, 232, 240),
            1,
        )

    if max_count > 0:
        for index, count in enumerate(counts):
            x0 = _PLOT_LEFT + int(index * plot_width / bins)
            x1 = _PLOT_LEFT + int((index + 1) * plot_width / bins)
            bar_height = int(count / max_count * plot_height)
            if bar_height <= 0:
                continue
            cv2.rectangle(
                canvas,
                (x0, baseline - bar_height),
                (max(x0 + 1, x1 - 1), baseline),
                _BAR_COLOR,
                -1,
            )

    cv2.line(
        canvas,
        (_PLOT_LEFT, _PLOT_TOP),
        (_PLOT_LEFT, baseline),
        _AXIS_COLOR,
        1,
    )
    cv2.line(
        canvas,
        (_PLOT_LEFT, baseline),
        (_PLOT_LEFT + plot_width, baseline),
        _AXIS_COLOR,
        1,
    )

    cv2.putText(
        canvas,
        "0",
        (_PLOT_LEFT, height - 24),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.45,
        _TEXT_COLOR,
        1,
        cv2.LINE_AA,
    )
    cv2.putText(
        canvas,
        "255",
        (_PLOT_LEFT + plot_width - 26, height - 24),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.45,
        _TEXT_COLOR,
        1,
        cv2.LINE_AA,
    )
    cv2.putText(
        canvas,
        "Pixel intensity",
        (_PLOT_LEFT + plot_width // 2 - 48, height - 6),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.45,
        _TEXT_COLOR,
        1,
        cv2.LINE_AA,
    )
    cv2.putText(
        canvas,
        "Frequency",
        (4, _PLOT_TOP - 8),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.45,
        _TEXT_COLOR,
        1,
        cv2.LINE_AA,
    )

    return canvas
