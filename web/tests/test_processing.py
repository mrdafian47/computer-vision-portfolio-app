from django.test import TestCase
from django.urls import reverse

from ..catalog import CATEGORIES
from .fixtures import (
    uploaded_bytes,
    uploaded_image,
    uploaded_shape_image,
    uploaded_texture_image,
)


def process_url(category_slug, feature_slug):
    return reverse("web:process", args=[category_slug, feature_slug])


def feature_url(category_slug, feature_slug):
    return reverse("web:feature", args=[category_slug, feature_slug])


class ProcessFeatureTests(TestCase):
    def test_resize_with_explicit_dimensions(self):
        response = self.client.post(
            process_url("basic", "resize"),
            {
                "image": uploaded_image(),
                "width": "32",
                "height": "24",
                "interpolation": "Linear",
            },
        )
        self.assertEqual(response.status_code, 200)
        result = response.context["result"]
        self.assertIsNotNone(result)
        self.assertIn("32x24", result["caption"])
        self.assertTrue(result["processed_uri"].startswith("data:image/png;base64,"))
        self.assertContains(response, "data-auto-open")

    def test_resize_with_width_only_preserves_aspect_ratio(self):
        response = self.client.post(
            process_url("basic", "resize"),
            {"image": uploaded_image(), "width": "32", "interpolation": "Linear"},
        )
        self.assertEqual(response.status_code, 200)
        self.assertIn("32x24", response.context["result"]["caption"])

    def test_resize_with_height_only_preserves_aspect_ratio(self):
        response = self.client.post(
            process_url("basic", "resize"),
            {"image": uploaded_image(), "height": "24", "interpolation": "Linear"},
        )
        self.assertEqual(response.status_code, 200)
        self.assertIn("32x24", response.context["result"]["caption"])

    def test_resize_requires_a_dimension(self):
        response = self.client.post(
            process_url("basic", "resize"),
            {"image": uploaded_image(), "interpolation": "Linear"},
        )
        self.assertEqual(response.status_code, 400)
        self.assertIn("params", response.context["errors"])

    def test_resize_rejects_unknown_interpolation(self):
        response = self.client.post(
            process_url("basic", "resize"),
            {
                "image": uploaded_image(),
                "width": "32",
                "height": "24",
                "interpolation": "bogus",
            },
        )
        self.assertEqual(response.status_code, 400)

    def test_resize_rejects_output_beyond_pixel_limit(self):
        response = self.client.post(
            process_url("basic", "resize"),
            {
                "image": uploaded_image(),
                "width": "4096",
                "height": "4096",
                "interpolation": "Linear",
            },
        )
        self.assertEqual(response.status_code, 400)

    def test_resize_preserves_submitted_values_on_error(self):
        response = self.client.post(
            process_url("basic", "resize"),
            {"image": uploaded_image(), "width": "abc", "height": "24"},
        )
        self.assertEqual(response.status_code, 400)
        self.assertEqual(response.context["values"]["width"], "abc")
        self.assertContains(response, 'value="abc"', status_code=400)

    def test_color_space_conversion(self):
        response = self.client.post(
            process_url("basic", "color-space-conversion"),
            {"image": uploaded_image(), "target": "Grayscale"},
        )
        self.assertEqual(response.status_code, 200)
        self.assertIn("grayscale", response.context["result"]["caption"].lower())

    def test_color_space_rejects_unknown_target(self):
        response = self.client.post(
            process_url("basic", "color-space-conversion"),
            {"image": uploaded_image(), "target": "CMYK"},
        )
        self.assertEqual(response.status_code, 400)

    def test_invalid_image_is_rejected(self):
        response = self.client.post(
            process_url("basic", "resize"),
            {
                "image": uploaded_bytes("fake.png", b"not an image"),
                "width": "32",
                "height": "24",
            },
        )
        self.assertEqual(response.status_code, 400)
        self.assertIn("image", response.context["errors"])

    def test_oversized_image_is_rejected(self):
        with self.settings(MAX_UPLOAD_BYTES=10):
            response = self.client.post(
                process_url("basic", "resize"),
                {"image": uploaded_image(), "width": "32", "height": "24"},
            )
        self.assertEqual(response.status_code, 400)
        self.assertIn("image", response.context["errors"])

    def test_unimplemented_feature_returns_404(self):
        response = self.client.post(
            process_url("feature-matching", "sift"),
            {"image": uploaded_image()},
        )
        self.assertEqual(response.status_code, 404)

    def test_get_is_not_allowed(self):
        response = self.client.get(process_url("basic", "resize"))
        self.assertEqual(response.status_code, 405)

    def test_scaling_with_factors(self):
        response = self.client.post(
            process_url("transformation", "scaling"),
            {
                "image": uploaded_image(),
                "fx": "2",
                "fy": "0.5",
                "interpolation": "Linear",
            },
        )
        self.assertEqual(response.status_code, 200)
        self.assertIn("128x24", response.context["result"]["caption"])

    def test_scaling_defaults_to_identity(self):
        response = self.client.post(
            process_url("transformation", "scaling"),
            {"image": uploaded_image(), "interpolation": "Linear"},
        )
        self.assertEqual(response.status_code, 200)
        self.assertIn("64x48", response.context["result"]["caption"])

    def test_scaling_rejects_invalid_factor(self):
        response = self.client.post(
            process_url("transformation", "scaling"),
            {"image": uploaded_image(), "fx": "abc", "fy": "1"},
        )
        self.assertEqual(response.status_code, 400)

    def test_scaling_rejects_out_of_range_factor(self):
        response = self.client.post(
            process_url("transformation", "scaling"),
            {"image": uploaded_image(), "fx": "5", "fy": "1"},
        )
        self.assertEqual(response.status_code, 400)

    def test_scaling_rejects_output_beyond_pixel_limit(self):
        with self.settings(MAX_IMAGE_PIXELS=100):
            response = self.client.post(
                process_url("transformation", "scaling"),
                {"image": uploaded_image(), "fx": "2", "fy": "2"},
            )
        self.assertEqual(response.status_code, 400)

    def test_scaling_rejects_unknown_interpolation(self):
        response = self.client.post(
            process_url("transformation", "scaling"),
            {
                "image": uploaded_image(),
                "fx": "2",
                "fy": "2",
                "interpolation": "bogus",
            },
        )
        self.assertEqual(response.status_code, 400)

    def test_gaussian_filter_with_kernel_and_sigma(self):
        response = self.client.post(
            process_url("filter", "gaussian-filter"),
            {
                "image": uploaded_image(),
                "kernel_size": "5",
                "sigma": "1.5",
            },
        )
        self.assertEqual(response.status_code, 200)
        caption = response.context["result"]["caption"]
        self.assertIn("5x5", caption)
        self.assertIn("1.5", caption)

    def test_gaussian_filter_defaults(self):
        response = self.client.post(
            process_url("filter", "gaussian-filter"),
            {"image": uploaded_image()},
        )
        self.assertEqual(response.status_code, 200)
        caption = response.context["result"]["caption"]
        self.assertIn("5x5", caption)
        self.assertIn("auto", caption)

    def test_gaussian_filter_rejects_even_kernel(self):
        response = self.client.post(
            process_url("filter", "gaussian-filter"),
            {"image": uploaded_image(), "kernel_size": "4"},
        )
        self.assertEqual(response.status_code, 400)

    def test_gaussian_filter_rejects_out_of_range_kernel(self):
        response = self.client.post(
            process_url("filter", "gaussian-filter"),
            {"image": uploaded_image(), "kernel_size": "33"},
        )
        self.assertEqual(response.status_code, 400)

    def test_gaussian_filter_rejects_negative_sigma(self):
        response = self.client.post(
            process_url("filter", "gaussian-filter"),
            {"image": uploaded_image(), "kernel_size": "5", "sigma": "-1"},
        )
        self.assertEqual(response.status_code, 400)

    def test_clahe_with_clip_limit_and_tile_grid(self):
        response = self.client.post(
            process_url("enhancement", "clahe"),
            {
                "image": uploaded_image(),
                "clip_limit": "3",
                "tile_grid_size": "4",
            },
        )
        self.assertEqual(response.status_code, 200)
        caption = response.context["result"]["caption"]
        self.assertIn("3", caption)
        self.assertIn("4x4", caption)

    def test_clahe_defaults(self):
        response = self.client.post(
            process_url("enhancement", "clahe"),
            {"image": uploaded_image()},
        )
        self.assertEqual(response.status_code, 200)
        caption = response.context["result"]["caption"]
        self.assertIn("2", caption)
        self.assertIn("8x8", caption)

    def test_clahe_rejects_out_of_range_clip_limit(self):
        response = self.client.post(
            process_url("enhancement", "clahe"),
            {"image": uploaded_image(), "clip_limit": "11"},
        )
        self.assertEqual(response.status_code, 400)

    def test_clahe_rejects_out_of_range_tile_grid(self):
        response = self.client.post(
            process_url("enhancement", "clahe"),
            {"image": uploaded_image(), "tile_grid_size": "17"},
        )
        self.assertEqual(response.status_code, 400)

    def test_clahe_rejects_non_numeric_parameter(self):
        response = self.client.post(
            process_url("enhancement", "clahe"),
            {"image": uploaded_image(), "clip_limit": "abc"},
        )
        self.assertEqual(response.status_code, 400)

    def test_gaussian_noise_with_mean_and_sigma(self):
        response = self.client.post(
            process_url("noise", "gaussian-noise"),
            {"image": uploaded_image(), "mean": "10", "sigma": "30"},
        )
        self.assertEqual(response.status_code, 200)
        caption = response.context["result"]["caption"]
        self.assertIn("mean 10", caption)
        self.assertIn("sigma 30", caption)

    def test_gaussian_noise_defaults(self):
        response = self.client.post(
            process_url("noise", "gaussian-noise"),
            {"image": uploaded_image()},
        )
        self.assertEqual(response.status_code, 200)
        caption = response.context["result"]["caption"]
        self.assertIn("mean 0", caption)
        self.assertIn("sigma 25", caption)

    def test_gaussian_noise_rejects_out_of_range_sigma(self):
        response = self.client.post(
            process_url("noise", "gaussian-noise"),
            {"image": uploaded_image(), "sigma": "101"},
        )
        self.assertEqual(response.status_code, 400)

    def test_gaussian_noise_rejects_out_of_range_mean(self):
        response = self.client.post(
            process_url("noise", "gaussian-noise"),
            {"image": uploaded_image(), "mean": "-51"},
        )
        self.assertEqual(response.status_code, 400)

    def test_gaussian_noise_rejects_non_numeric_parameter(self):
        response = self.client.post(
            process_url("noise", "gaussian-noise"),
            {"image": uploaded_image(), "sigma": "abc"},
        )
        self.assertEqual(response.status_code, 400)

    def test_grayscale_histogram_with_bins(self):
        response = self.client.post(
            process_url("histogram", "grayscale-histogram"),
            {"image": uploaded_image(), "bins": "64"},
        )
        self.assertEqual(response.status_code, 200)
        self.assertIn("64 bins", response.context["result"]["caption"])

    def test_grayscale_histogram_defaults_to_256_bins(self):
        response = self.client.post(
            process_url("histogram", "grayscale-histogram"),
            {"image": uploaded_image()},
        )
        self.assertEqual(response.status_code, 200)
        self.assertIn("256 bins", response.context["result"]["caption"])

    def test_grayscale_histogram_rejects_out_of_range_bins(self):
        for bins in ("8", "300"):
            with self.subTest(bins=bins):
                response = self.client.post(
                    process_url("histogram", "grayscale-histogram"),
                    {"image": uploaded_image(), "bins": bins},
                )
                self.assertEqual(response.status_code, 400)

    def test_grayscale_histogram_rejects_non_numeric_bins(self):
        response = self.client.post(
            process_url("histogram", "grayscale-histogram"),
            {"image": uploaded_image(), "bins": "abc"},
        )
        self.assertEqual(response.status_code, 400)

    def test_morphology_with_parameters(self):
        response = self.client.post(
            process_url("morphology", "morphology-operations"),
            {
                "image": uploaded_image(),
                "operation": "Erode",
                "kernel_shape": "Ellipse",
                "kernel_size": "3",
                "iterations": "2",
            },
        )
        self.assertEqual(response.status_code, 200)
        caption = response.context["result"]["caption"]
        self.assertIn("Erode", caption)
        self.assertIn("3x3", caption)
        self.assertIn("ellipse", caption)
        self.assertIn("2 iteration", caption)

    def test_morphology_defaults(self):
        response = self.client.post(
            process_url("morphology", "morphology-operations"),
            {"image": uploaded_image()},
        )
        self.assertEqual(response.status_code, 200)
        caption = response.context["result"]["caption"]
        self.assertIn("Open", caption)
        self.assertIn("5x5", caption)
        self.assertIn("rectangle", caption)
        self.assertIn("1 iteration", caption)

    def test_morphology_rejects_even_kernel(self):
        response = self.client.post(
            process_url("morphology", "morphology-operations"),
            {"image": uploaded_image(), "kernel_size": "4"},
        )
        self.assertEqual(response.status_code, 400)

    def test_morphology_rejects_out_of_range_kernel(self):
        response = self.client.post(
            process_url("morphology", "morphology-operations"),
            {"image": uploaded_image(), "kernel_size": "33"},
        )
        self.assertEqual(response.status_code, 400)

    def test_morphology_rejects_unknown_operation(self):
        response = self.client.post(
            process_url("morphology", "morphology-operations"),
            {"image": uploaded_image(), "operation": "bogus"},
        )
        self.assertEqual(response.status_code, 400)

    def test_morphology_rejects_unknown_kernel_shape(self):
        response = self.client.post(
            process_url("morphology", "morphology-operations"),
            {"image": uploaded_image(), "kernel_shape": "bogus"},
        )
        self.assertEqual(response.status_code, 400)

    def test_morphology_rejects_out_of_range_iterations(self):
        for iterations in ("0", "11"):
            with self.subTest(iterations=iterations):
                response = self.client.post(
                    process_url("morphology", "morphology-operations"),
                    {"image": uploaded_image(), "iterations": iterations},
                )
                self.assertEqual(response.status_code, 400)

    def test_contour_detection_with_parameters(self):
        response = self.client.post(
            process_url("contour", "contour-detection"),
            {
                "image": uploaded_shape_image(),
                "threshold": "127",
                "retrieval": "External",
                "min_area": "0",
            },
        )
        self.assertEqual(response.status_code, 200)
        self.assertIn("Detected 1 contour", response.context["result"]["caption"])

    def test_contour_detection_min_area_filters_result(self):
        response = self.client.post(
            process_url("contour", "contour-detection"),
            {"image": uploaded_shape_image(), "min_area": "1000"},
        )
        self.assertEqual(response.status_code, 200)
        self.assertIn("Detected 0 contour", response.context["result"]["caption"])

    def test_contour_detection_defaults(self):
        response = self.client.post(
            process_url("contour", "contour-detection"),
            {"image": uploaded_shape_image()},
        )
        self.assertEqual(response.status_code, 200)
        self.assertIn("Detected 1 contour", response.context["result"]["caption"])

    def test_contour_detection_rejects_invalid_threshold(self):
        response = self.client.post(
            process_url("contour", "contour-detection"),
            {"image": uploaded_shape_image(), "threshold": "300"},
        )
        self.assertEqual(response.status_code, 400)

    def test_contour_detection_rejects_unknown_retrieval(self):
        response = self.client.post(
            process_url("contour", "contour-detection"),
            {"image": uploaded_shape_image(), "retrieval": "bogus"},
        )
        self.assertEqual(response.status_code, 400)

    def test_contour_detection_rejects_negative_min_area(self):
        response = self.client.post(
            process_url("contour", "contour-detection"),
            {"image": uploaded_shape_image(), "min_area": "-1"},
        )
        self.assertEqual(response.status_code, 400)

    def test_contour_detection_rejects_non_numeric_threshold(self):
        response = self.client.post(
            process_url("contour", "contour-detection"),
            {"image": uploaded_shape_image(), "threshold": "abc"},
        )
        self.assertEqual(response.status_code, 400)

    def test_face_detection_defaults_on_blank_image(self):
        response = self.client.post(
            process_url("detection", "face"),
            {"image": uploaded_image()},
        )
        self.assertEqual(response.status_code, 200)
        self.assertIn("No faces detected", response.context["result"]["caption"])

    def test_face_detection_rejects_invalid_scale_factor(self):
        response = self.client.post(
            process_url("detection", "face"),
            {"image": uploaded_image(), "scale_factor": "1.0"},
        )
        self.assertEqual(response.status_code, 400)

    def test_face_detection_rejects_out_of_range_min_neighbors(self):
        response = self.client.post(
            process_url("detection", "face"),
            {"image": uploaded_image(), "min_neighbors": "0"},
        )
        self.assertEqual(response.status_code, 400)

    def test_face_detection_rejects_out_of_range_min_size(self):
        response = self.client.post(
            process_url("detection", "face"),
            {"image": uploaded_image(), "min_size": "5"},
        )
        self.assertEqual(response.status_code, 400)

    def test_face_detection_rejects_non_numeric_parameter(self):
        response = self.client.post(
            process_url("detection", "face"),
            {"image": uploaded_image(), "min_neighbors": "abc"},
        )
        self.assertEqual(response.status_code, 400)

    def test_orb_matching_with_two_images(self):
        response = self.client.post(
            process_url("feature-matching", "orb"),
            {
                "reference_image": uploaded_texture_image(),
                "query_image": uploaded_texture_image(),
                "n_features": "500",
                "ratio": "0.75",
            },
        )
        self.assertEqual(response.status_code, 200)
        self.assertIn("Matched", response.context["result"]["caption"])
        self.assertEqual(
            len(response.context["result"]["original_images"]), 2
        )

    def test_orb_requires_second_image(self):
        response = self.client.post(
            process_url("feature-matching", "orb"),
            {"reference_image": uploaded_texture_image()},
        )
        self.assertEqual(response.status_code, 400)
        self.assertIn("query_image", response.context["errors"])

    def test_orb_rejects_invalid_second_image(self):
        response = self.client.post(
            process_url("feature-matching", "orb"),
            {
                "reference_image": uploaded_texture_image(),
                "query_image": uploaded_bytes("bad.png", b"not an image"),
            },
        )
        self.assertEqual(response.status_code, 400)
        self.assertIn("query_image", response.context["errors"])

    def test_orb_rejects_out_of_range_n_features(self):
        response = self.client.post(
            process_url("feature-matching", "orb"),
            {
                "reference_image": uploaded_texture_image(),
                "query_image": uploaded_texture_image(),
                "n_features": "0",
            },
        )
        self.assertEqual(response.status_code, 400)

    def test_orb_rejects_out_of_range_ratio(self):
        response = self.client.post(
            process_url("feature-matching", "orb"),
            {
                "reference_image": uploaded_texture_image(),
                "query_image": uploaded_texture_image(),
                "ratio": "1.0",
            },
        )
        self.assertEqual(response.status_code, 400)

    def test_orb_rejects_non_numeric_parameter(self):
        response = self.client.post(
            process_url("feature-matching", "orb"),
            {
                "reference_image": uploaded_texture_image(),
                "query_image": uploaded_texture_image(),
                "n_features": "abc",
            },
        )
        self.assertEqual(response.status_code, 400)

    def test_every_catalog_feature_has_a_reachable_page(self):
        for category in CATEGORIES:
            for feature in category["features"]:
                with self.subTest(
                    category=category["slug"], feature=feature["slug"]
                ):
                    response = self.client.get(
                        feature_url(category["slug"], feature["slug"])
                    )
                    self.assertEqual(response.status_code, 200)
