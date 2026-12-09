import unittest

import numpy as np

from opencv.histogram.grayscale import (
    compute_grayscale_histogram,
    render_grayscale_histogram,
)


def make_image(value=128, width=20, height=10):
    return np.full((height, width, 3), value, dtype=np.uint8)


class ComputeGrayscaleHistogramTests(unittest.TestCase):
    def test_counts_pixels_at_intensity(self):
        counts = compute_grayscale_histogram(make_image(128), bins=256)
        self.assertEqual(counts.shape, (256,))
        self.assertEqual(counts[128], 200)
        self.assertEqual(counts.sum(), 200)

    def test_color_image_is_converted_to_grayscale(self):
        counts = compute_grayscale_histogram(make_image(0), bins=64)
        self.assertEqual(counts.shape, (64,))
        self.assertEqual(counts.sum(), 200)

    def test_grayscale_input_is_supported(self):
        grayscale = make_image()[..., 0]
        counts = compute_grayscale_histogram(grayscale, bins=256)
        self.assertEqual(counts[128], 200)

    def test_rejects_empty_image(self):
        with self.assertRaises(ValueError):
            compute_grayscale_histogram(np.array([], dtype=np.uint8))

    def test_rejects_invalid_bins(self):
        with self.assertRaises(ValueError):
            compute_grayscale_histogram(make_image(), bins=0)
        with self.assertRaises(ValueError):
            compute_grayscale_histogram(make_image(), bins=257)


class RenderGrayscaleHistogramTests(unittest.TestCase):
    def test_returns_chart_image(self):
        chart = render_grayscale_histogram(make_image())
        self.assertEqual(chart.shape, (400, 640, 3))
        self.assertEqual(chart.dtype, np.uint8)

    def test_chart_is_not_blank(self):
        chart = render_grayscale_histogram(make_image())
        self.assertTrue(np.any(chart != 255))

    def test_respects_custom_canvas_size(self):
        chart = render_grayscale_histogram(make_image(), width=320, height=200)
        self.assertEqual(chart.shape, (200, 320, 3))

    def test_rejects_too_small_canvas(self):
        with self.assertRaises(ValueError):
            render_grayscale_histogram(make_image(), width=50, height=50)
