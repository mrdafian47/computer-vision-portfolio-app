"""ORB feature detection and matching."""

from __future__ import annotations

import cv2
import numpy as np

MAX_DRAWN_MATCHES = 50


def _to_grayscale(image: np.ndarray) -> np.ndarray:
    if image.ndim == 3:
        return cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    if image.ndim == 2:
        return image
    raise ValueError("image must be a 2-D or 3-D array")


def detect_and_match_orb(
    reference: np.ndarray,
    query: np.ndarray,
    n_features: int = 500,
    ratio: float = 0.75,
):
    """Detect ORB keypoints and match descriptors between two images.

    Returns ``(reference_keypoints, query_keypoints, matches)`` where
    ``matches`` are the good matches that survive Lowe's ratio test,
    sorted by distance. Raises ``ValueError`` for empty images, a
    non-positive ``n_features``, or a ratio outside ``(0, 1)``.
    """
    if reference is None or reference.size == 0:
        raise ValueError("reference image must not be empty")
    if query is None or query.size == 0:
        raise ValueError("query image must not be empty")
    if n_features <= 0:
        raise ValueError("n_features must be positive")
    if not 0 < ratio < 1:
        raise ValueError("ratio must be between 0 and 1")

    orb = cv2.ORB_create(nfeatures=int(n_features))
    keypoints_reference, descriptors_reference = orb.detectAndCompute(
        _to_grayscale(reference), None
    )
    keypoints_query, descriptors_query = orb.detectAndCompute(
        _to_grayscale(query), None
    )

    if (
        descriptors_reference is None
        or descriptors_query is None
        or len(keypoints_reference) < 2
        or len(keypoints_query) < 2
    ):
        return keypoints_reference, keypoints_query, []

    matcher = cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=False)
    knn_matches = matcher.knnMatch(descriptors_reference, descriptors_query, k=2)

    good_matches = []
    for pair in knn_matches:
        if len(pair) < 2:
            continue
        best, second = pair
        if best.distance < ratio * second.distance:
            good_matches.append(best)

    good_matches.sort(key=lambda match: match.distance)
    return keypoints_reference, keypoints_query, good_matches


def draw_orb_matches(
    reference: np.ndarray,
    query: np.ndarray,
    keypoints_reference,
    keypoints_query,
    matches,
    max_matches: int = MAX_DRAWN_MATCHES,
) -> np.ndarray:
    """Return a side-by-side visualization of the matched keypoints."""
    if reference is None or reference.size == 0:
        raise ValueError("reference image must not be empty")
    if query is None or query.size == 0:
        raise ValueError("query image must not be empty")
    if max_matches < 1:
        raise ValueError("max_matches must be at least 1")

    return cv2.drawMatches(
        reference,
        keypoints_reference,
        query,
        keypoints_query,
        list(matches)[: int(max_matches)],
        None,
        flags=cv2.DrawMatchesFlags_NOT_DRAW_SINGLE_POINTS,
    )
