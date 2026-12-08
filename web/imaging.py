"""Validation, decoding, and encoding helpers for uploaded images.

Uploads are untrusted: size and pixel limits are enforced server-side and
the actual image content is verified instead of trusting filenames or
browser-provided MIME types.
"""

from __future__ import annotations

import base64
from dataclasses import dataclass
from io import BytesIO

import cv2
import numpy as np
from django.conf import settings
from PIL import Image, UnidentifiedImageError


class ImageValidationError(Exception):
    """A user-correctable problem with an uploaded image."""


@dataclass(frozen=True)
class DecodedImage:
    """A validated image ready for OpenCV processing.

    ``array`` is a ``uint8`` BGR array with shape ``(height, width, 3)``.
    """

    array: np.ndarray
    format: str
    width: int
    height: int


def _validate_dimensions(width: int, height: int) -> None:
    if width <= 0 or height <= 0:
        raise ImageValidationError("The image has invalid dimensions.")

    if (
        width > settings.MAX_IMAGE_WIDTH
        or height > settings.MAX_IMAGE_HEIGHT
        or width * height > settings.MAX_IMAGE_PIXELS
    ):
        raise ImageValidationError(
            "The image dimensions are too large. Maximum is "
            f"{settings.MAX_IMAGE_WIDTH}x{settings.MAX_IMAGE_HEIGHT} pixels "
            f"and {settings.MAX_IMAGE_PIXELS:,} total pixels."
        )


def decode_image_upload(upload) -> DecodedImage:
    """Validate an uploaded file and decode it to a BGR NumPy array.

    Raises ``ImageValidationError`` with a user-safe message when the
    upload is missing, empty, oversized, unsupported, corrupt, or beyond
    the configured dimension limits.
    """
    if upload is None:
        raise ImageValidationError("Please choose an image to upload.")

    size = getattr(upload, "size", None) or 0
    if size <= 0:
        raise ImageValidationError("The uploaded image is empty.")
    if size > settings.MAX_UPLOAD_BYTES:
        raise ImageValidationError(
            "The image is too large. Maximum size is "
            f"{settings.MAX_UPLOAD_BYTES // (1024 * 1024)} MiB per image."
        )

    data = upload.read()
    upload.seek(0)

    if not data:
        raise ImageValidationError("The uploaded image is empty.")
    if len(data) > settings.MAX_UPLOAD_BYTES:
        raise ImageValidationError(
            "The image is too large. Maximum size is "
            f"{settings.MAX_UPLOAD_BYTES // (1024 * 1024)} MiB per image."
        )

    try:
        with Image.open(BytesIO(data)) as probe:
            image_format = (probe.format or "").upper()
            width, height = probe.size
    except (UnidentifiedImageError, OSError, ValueError) as exc:
        raise ImageValidationError(
            "The file is not a valid image. Use a PNG or JPG/JPEG image."
        ) from exc

    if image_format not in settings.ALLOWED_IMAGE_FORMATS:
        allowed = " or ".join(settings.ALLOWED_IMAGE_FORMATS)
        raise ImageValidationError(
            f"Unsupported image format. Allowed formats are {allowed}."
        )

    _validate_dimensions(width, height)

    buffer = np.frombuffer(data, dtype=np.uint8)
    array = cv2.imdecode(buffer, cv2.IMREAD_COLOR)
    if array is None or array.size == 0:
        raise ImageValidationError(
            "The image could not be decoded. It may be corrupted."
        )

    # IMREAD_COLOR returns 3-channel uint8 BGR, but normalize defensively
    # in case decoder behavior changes.
    if array.dtype != np.uint8:
        array = np.clip(array, 0, 255).astype(np.uint8)
    if array.ndim == 2:
        array = cv2.cvtColor(array, cv2.COLOR_GRAY2BGR)

    height, width = array.shape[:2]
    _validate_dimensions(width, height)

    return DecodedImage(
        array=array,
        format=image_format,
        width=width,
        height=height,
    )


def encode_png(array: np.ndarray) -> bytes:
    """Encode a BGR (or grayscale) array as PNG bytes."""
    if array is None or getattr(array, "size", 0) == 0:
        raise ValueError("Cannot encode an empty image.")

    success, buffer = cv2.imencode(".png", array)
    if not success:
        raise RuntimeError("The processed image could not be encoded.")
    return buffer.tobytes()


def png_data_uri(array: np.ndarray) -> str:
    """Encode an array as a base64 PNG data URI for HTML previews."""
    encoded = base64.b64encode(encode_png(array)).decode("ascii")
    return f"data:image/png;base64,{encoded}"
