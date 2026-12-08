import unittest

import numpy as np

from opencv.basic.color_space import convert_color_space
from opencv.basic.resize import resize_image


def make_image(width=20, height=10):
    return np.zeros((height, width, 3), dtype=np.uint8)


class ResizeImageTests(unittest.TestCase):
    def test_resizes_to_target_dimensions(self):
        result = resize_image(make_image(), width=40, height=20)
        self.assertEqual(result.shape, (20, 40, 3))
        self.assertEqual(result.dtype, np.uint8)

    def test_interpolation_is_case_insensitive(self):
        result = resize_image(make_image(), width=5, height=5, interpolation="CUBIC")
        self.assertEqual(result.shape, (5, 5, 3))

    def test_rejects_empty_image(self):
        with self.assertRaises(ValueError):
            resize_image(np.array([], dtype=np.uint8), width=10, height=10)

    def test_rejects_non_positive_dimensions(self):
        with self.assertRaises(ValueError):
            resize_image(make_image(), width=0, height=10)
        with self.assertRaises(ValueError):
            resize_image(make_image(), width=10, height=-1)

    def test_rejects_unknown_interpolation(self):
        with self.assertRaises(ValueError):
            resize_image(make_image(), width=10, height=10, interpolation="bogus")


class ConvertColorSpaceTests(unittest.TestCase):
    def test_grayscale_returns_single_channel(self):
        result = convert_color_space(make_image(), "Grayscale")
        self.assertEqual(result.shape, (10, 20))
        self.assertEqual(result.dtype, np.uint8)

    def test_hsv_returns_three_channels(self):
        result = convert_color_space(make_image(), "HSV")
        self.assertEqual(result.shape, (10, 20, 3))

    def test_rgb_swaps_red_and_blue_channels(self):
        image = np.zeros((2, 2, 3), dtype=np.uint8)
        image[..., 0] = 10  # blue
        image[..., 2] = 30  # red

        result = convert_color_space(image, "RGB")

        self.assertEqual(result[0, 0, 0], 30)
        self.assertEqual(result[0, 0, 2], 10)

    def test_rejects_empty_image(self):
        with self.assertRaises(ValueError):
            convert_color_space(np.array([], dtype=np.uint8), "Grayscale")

    def test_rejects_unknown_target(self):
        with self.assertRaises(ValueError):
            convert_color_space(make_image(), "CMYK")
