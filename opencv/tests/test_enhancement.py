import unittest

import numpy as np

from opencv.enhancement.clahe import apply_clahe


def make_image(width=32, height=24):
    ramp = np.tile(np.linspace(90, 130, width, dtype=np.uint8), (height, 1))
    return np.dstack([ramp, ramp, ramp])


class ClaheTests(unittest.TestCase):
    def test_preserves_shape_and_dtype_for_color(self):
        result = apply_clahe(make_image(), clip_limit=2.0, tile_grid_size=8)
        self.assertEqual(result.shape, (24, 32, 3))
        self.assertEqual(result.dtype, np.uint8)

    def test_preserves_grayscale_shape(self):
        grayscale = make_image()[..., 0]
        result = apply_clahe(grayscale)
        self.assertEqual(result.shape, (24, 32))
        self.assertEqual(result.dtype, np.uint8)

    def test_increases_contrast_on_low_contrast_image(self):
        image = make_image()
        result = apply_clahe(image, clip_limit=4.0, tile_grid_size=4)
        self.assertGreater(result.std(), image.std())

    def test_rejects_empty_image(self):
        with self.assertRaises(ValueError):
            apply_clahe(np.array([], dtype=np.uint8))

    def test_rejects_non_positive_clip_limit(self):
        with self.assertRaises(ValueError):
            apply_clahe(make_image(), clip_limit=0)

    def test_rejects_non_positive_tile_grid(self):
        with self.assertRaises(ValueError):
            apply_clahe(make_image(), tile_grid_size=0)
