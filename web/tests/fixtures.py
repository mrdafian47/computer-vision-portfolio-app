"""Synthetic image fixtures shared by the test modules."""

import cv2
import numpy as np
from django.core.files.uploadedfile import SimpleUploadedFile


def make_image(width=64, height=48, color=(0, 0, 255)):
    """Return a solid-color BGR test image."""
    image = np.zeros((height, width, 3), dtype=np.uint8)
    image[:, :] = color
    return image


def encode_image(image, extension=".png"):
    """Encode a NumPy array as image bytes."""
    success, buffer = cv2.imencode(extension, image)
    assert success, "test fixture could not encode image"
    return buffer.tobytes()


def uploaded_image(
    name="test.png",
    width=64,
    height=48,
    extension=".png",
    content_type="image/png",
):
    """Return a ``SimpleUploadedFile`` containing a valid encoded image."""
    data = encode_image(make_image(width, height), extension)
    return SimpleUploadedFile(name, data, content_type=content_type)


def uploaded_bytes(name="test.png", data=b"", content_type="image/png"):
    """Return a ``SimpleUploadedFile`` with arbitrary bytes."""
    return SimpleUploadedFile(name, data, content_type=content_type)


def uploaded_shape_image(name="shapes.png", width=64, height=48):
    """Return an upload containing a bright square on a black background."""
    image = np.zeros((height, width, 3), dtype=np.uint8)
    image[10:30, 10:30] = 255
    return SimpleUploadedFile(name, encode_image(image), content_type="image/png")


def uploaded_texture_image(name="texture.png", width=128, height=96, seed=0):
    """Return an upload containing deterministic random texture."""
    rng = np.random.default_rng(seed)
    image = rng.integers(0, 256, size=(height, width, 3), dtype=np.uint8)
    return SimpleUploadedFile(name, encode_image(image), content_type="image/png")
