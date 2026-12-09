import unittest

import numpy as np

from opencv.morphology.operations import apply_morphology


def make_binary_square(size=100, square=40):
    image = np.zeros((size, size), dtype=np.uint8)
    start = (size - square) // 2
    image[start : start + square, start : start + square] = 255
    return image


class MorphologyTests(unittest.TestCase):
    def test_preserves_shape_and_dtype(self):
        result = apply_morphology(make_binary_square(), kernel_size=5)
        self.assertEqual(result.shape, (100, 100))
        self.assertEqual(result.dtype, np.uint8)

    def test_erode_shrinks_foreground(self):
        image = make_binary_square()
        result = apply_morphology(image, operation="erode", kernel_size=5)
        self.assertLess(np.count_nonzero(result), np.count_nonzero(image))

    def test_dilate_grows_foreground(self):
        image = make_binary_square()
        result = apply_morphology(image, operation="dilate", kernel_size=5)
        self.assertGreater(np.count_nonzero(result), np.count_nonzero(image))

    def test_open_removes_small_specks(self):
        image = make_binary_square()
        image[5, 5] = 255
        result = apply_morphology(image, operation="open", kernel_size=5)
        self.assertEqual(result[5, 5], 0)

    def test_close_fills_small_holes(self):
        image = make_binary_square()
        image[50, 50] = 0
        result = apply_morphology(image, operation="close", kernel_size=5)
        self.assertEqual(result[50, 50], 255)

    def test_color_image_is_supported(self):
        color = np.dstack([make_binary_square()] * 3)
        result = apply_morphology(color, kernel_size=3)
        self.assertEqual(result.shape, (100, 100, 3))

    def test_rejects_empty_image(self):
        with self.assertRaises(ValueError):
            apply_morphology(np.array([], dtype=np.uint8))

    def test_rejects_even_kernel(self):
        with self.assertRaises(ValueError):
            apply_morphology(make_binary_square(), kernel_size=4)

    def test_rejects_unknown_operation(self):
        with self.assertRaises(ValueError):
            apply_morphology(make_binary_square(), operation="bogus")

    def test_rejects_unknown_kernel_shape(self):
        with self.assertRaises(ValueError):
            apply_morphology(make_binary_square(), kernel_shape="bogus")

    def test_rejects_zero_iterations(self):
        with self.assertRaises(ValueError):
            apply_morphology(make_binary_square(), iterations=0)
