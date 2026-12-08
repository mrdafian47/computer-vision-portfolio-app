import cv2
import numpy as np
from django.test import SimpleTestCase
from PIL import Image
from io import BytesIO

from ..imaging import (
    ImageValidationError,
    decode_image_upload,
    encode_png,
    png_data_uri,
)
from .fixtures import encode_image, make_image, uploaded_bytes, uploaded_image


def gif_bytes():
    buffer = BytesIO()
    Image.new("RGB", (8, 8), "red").save(buffer, format="GIF")
    return buffer.getvalue()


class DecodeImageUploadTests(SimpleTestCase):
    def test_valid_png_is_decoded_to_bgr_array(self):
        decoded = decode_image_upload(
            uploaded_image("sample.png", width=64, height=48)
        )
        self.assertEqual(decoded.format, "PNG")
        self.assertEqual(decoded.width, 64)
        self.assertEqual(decoded.height, 48)
        self.assertEqual(decoded.array.shape, (48, 64, 3))
        self.assertEqual(decoded.array.dtype, np.uint8)

    def test_valid_jpeg_is_decoded(self):
        decoded = decode_image_upload(
            uploaded_image(
                "sample.jpg",
                extension=".jpg",
                content_type="image/jpeg",
            )
        )
        self.assertEqual(decoded.format, "JPEG")
        self.assertEqual(decoded.array.shape, (48, 64, 3))

    def test_grayscale_png_is_normalized_to_three_channels(self):
        grayscale = np.zeros((20, 30), dtype=np.uint8)
        data = encode_image(grayscale)
        decoded = decode_image_upload(uploaded_bytes("gray.png", data))
        self.assertEqual(decoded.array.shape, (20, 30, 3))

    def test_missing_upload_is_rejected(self):
        with self.assertRaises(ImageValidationError):
            decode_image_upload(None)

    def test_empty_upload_is_rejected(self):
        with self.assertRaises(ImageValidationError):
            decode_image_upload(uploaded_bytes("empty.png", b""))

    def test_oversized_upload_is_rejected(self):
        with self.settings(MAX_UPLOAD_BYTES=10):
            with self.assertRaises(ImageValidationError):
                decode_image_upload(uploaded_bytes("big.png", b"x" * 11))

    def test_upload_at_exact_size_limit_is_accepted(self):
        data = encode_image(make_image(16, 16))
        with self.settings(MAX_UPLOAD_BYTES=len(data)):
            decoded = decode_image_upload(uploaded_bytes("limit.png", data))
        self.assertEqual(decoded.array.shape, (16, 16, 3))

    def test_upload_one_byte_over_limit_is_rejected(self):
        data = encode_image(make_image(16, 16))
        with self.settings(MAX_UPLOAD_BYTES=len(data) - 1):
            with self.assertRaises(ImageValidationError):
                decode_image_upload(uploaded_bytes("limit.png", data))

    def test_unsupported_format_is_rejected(self):
        with self.assertRaises(ImageValidationError):
            decode_image_upload(uploaded_bytes("sample.gif", gif_bytes()))

    def test_corrupt_image_is_rejected(self):
        with self.assertRaises(ImageValidationError):
            decode_image_upload(uploaded_bytes("broken.png", b"not an image"))

    def test_spoofed_extension_is_rejected(self):
        with self.assertRaises(ImageValidationError):
            decode_image_upload(uploaded_bytes("fake.jpg", b"plain text"))

    def test_excessive_width_is_rejected(self):
        data = encode_image(make_image(5000, 10))
        with self.assertRaises(ImageValidationError):
            decode_image_upload(uploaded_bytes("wide.png", data))

    def test_excessive_height_is_rejected(self):
        data = encode_image(make_image(10, 5000))
        with self.assertRaises(ImageValidationError):
            decode_image_upload(uploaded_bytes("tall.png", data))

    def test_excessive_pixel_count_is_rejected(self):
        data = encode_image(make_image(20, 20))
        with self.settings(MAX_IMAGE_PIXELS=100):
            with self.assertRaises(ImageValidationError):
                decode_image_upload(uploaded_bytes("many.png", data))


class EncodeImageTests(SimpleTestCase):
    def test_encode_png_roundtrip(self):
        image = make_image(32, 24, color=(10, 20, 30))
        encoded = encode_png(image)
        decoded = cv2.imdecode(
            np.frombuffer(encoded, dtype=np.uint8), cv2.IMREAD_COLOR
        )
        np.testing.assert_array_equal(decoded, image)

    def test_encode_png_rejects_empty_array(self):
        with self.assertRaises(ValueError):
            encode_png(np.array([], dtype=np.uint8))

    def test_png_data_uri_prefix(self):
        uri = png_data_uri(make_image(8, 8))
        self.assertTrue(uri.startswith("data:image/png;base64,"))
