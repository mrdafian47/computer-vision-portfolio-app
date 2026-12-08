"""Django forms for image uploads.

The processing views will use these forms once the first algorithms are
wired up. Upload validation lives in ``web.imaging`` so it can also be
reused outside forms.
"""

from django import forms

from .imaging import ImageValidationError, decode_image_upload


class ImageUploadForm(forms.Form):
    """Validate a single uploaded image.

    On success, ``decoded_image`` holds the validated
    :class:`web.imaging.DecodedImage` so views do not decode twice.
    """

    image = forms.FileField(
        label="Image",
        help_text="PNG or JPG/JPEG, maximum 2 MiB.",
        widget=forms.ClearableFileInput(
            attrs={"accept": "image/png,image/jpeg"}
        ),
    )

    def clean_image(self):
        upload = self.cleaned_data["image"]
        try:
            self.decoded_image = decode_image_upload(upload)
        except ImageValidationError as exc:
            raise forms.ValidationError(str(exc)) from exc
        return upload
