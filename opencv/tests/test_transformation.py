import unittest

import numpy as np

from opencv.transformation.scaling import scale_image


def make_image(width=20, height=10):
    return np.zeros((height, width, 3), dtype=np.uint8)


class ScaleImageTests(unittest.TestCase):
    def test_scales_dimensions(self):
        result = scale_image(make_image(20, 10), fx=2.0, fy=0.5)
        self.assertEqual(result.shape, (5, 40, 3))
        self.assertEqual(result.dtype, np.uint8)

    def test_interpolation_is_case_insensitive(self):
        result = scale_image(make_image(), fx=1.5, fy=1.5, interpolation="CUBIC")
        self.assertEqual(result.shape, (15, 30, 3))

    def test_rejects_empty_image(self):
        with self.assertRaises(ValueError):
            scale_image(np.array([], dtype=np.uint8), fx=1.0, fy=1.0)

    def test_rejects_non_positive_factors(self):
        with self.assertRaises(ValueError):
            scale_image(make_image(), fx=0, fy=1.0)
        with self.assertRaises(ValueError):
            scale_image(make_image(), fx=1.0, fy=-1)

    def test_rejects_unknown_interpolation(self):
        with self.assertRaises(ValueError):
            scale_image(make_image(), fx=1.0, fy=1.0, interpolation="bogus")
