from django.test import SimpleTestCase

from ..forms import ImageUploadForm
from .fixtures import uploaded_bytes, uploaded_image


class ImageUploadFormTests(SimpleTestCase):
    def test_valid_upload_populates_decoded_image(self):
        form = ImageUploadForm(files={"image": uploaded_image()})
        self.assertTrue(form.is_valid())
        self.assertEqual(form.decoded_image.array.shape, (48, 64, 3))

    def test_invalid_upload_returns_form_error(self):
        form = ImageUploadForm(
            files={"image": uploaded_bytes("fake.png", b"not an image")}
        )
        self.assertFalse(form.is_valid())
        self.assertIn("not a valid image", form.errors["image"][0])

    def test_missing_upload_is_required(self):
        form = ImageUploadForm(files={})
        self.assertFalse(form.is_valid())
        self.assertIn("image", form.errors)
