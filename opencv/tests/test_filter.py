import unittest

import numpy as np

from opencv.filter.gaussian import gaussian_blur


def make_image(width=20, height=10):
    return np.zeros((height, width, 3), dtype=np.uint8)


class GaussianBlurTests(unittest.TestCase):
    def test_preserves_shape_and_dtype(self):
        result = gaussian_blur(make_image(), kernel_size=5, sigma=1.5)
        self.assertEqual(result.shape, (10, 20, 3))
        self.assertEqual(result.dtype, np.uint8)

    def test_zero_sigma_is_allowed(self):
        result = gaussian_blur(make_image(), kernel_size=3)
        self.assertEqual(result.shape, (10, 20, 3))

    def test_rejects_empty_image(self):
        with self.assertRaises(ValueError):
            gaussian_blur(np.array([], dtype=np.uint8), kernel_size=3)

    def test_rejects_even_kernel(self):
        with self.assertRaises(ValueError):
            gaussian_blur(make_image(), kernel_size=4)

    def test_rejects_non_positive_kernel(self):
        with self.assertRaises(ValueError):
            gaussian_blur(make_image(), kernel_size=0)

    def test_rejects_negative_sigma(self):
        with self.assertRaises(ValueError):
            gaussian_blur(make_image(), kernel_size=3, sigma=-1)
