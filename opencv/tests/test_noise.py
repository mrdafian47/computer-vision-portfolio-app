import unittest

import numpy as np

from opencv.noise.gaussian import add_gaussian_noise


def make_image(width=20, height=10):
    return np.full((height, width, 3), 128, dtype=np.uint8)


class GaussianNoiseTests(unittest.TestCase):
    def test_preserves_shape_and_dtype(self):
        result = add_gaussian_noise(make_image(), mean=0, sigma=25, seed=1)
        self.assertEqual(result.shape, (10, 20, 3))
        self.assertEqual(result.dtype, np.uint8)

    def test_seed_makes_output_deterministic(self):
        first = add_gaussian_noise(make_image(), sigma=25, seed=7)
        second = add_gaussian_noise(make_image(), sigma=25, seed=7)
        np.testing.assert_array_equal(first, second)

    def test_different_seeds_produce_different_noise(self):
        first = add_gaussian_noise(make_image(), sigma=25, seed=1)
        second = add_gaussian_noise(make_image(), sigma=25, seed=2)
        self.assertFalse(np.array_equal(first, second))

    def test_zero_sigma_returns_original_pixels(self):
        image = make_image()
        result = add_gaussian_noise(image, mean=0, sigma=0, seed=1)
        np.testing.assert_array_equal(result, image)

    def test_grayscale_shape_preserved(self):
        grayscale = make_image()[..., 0]
        result = add_gaussian_noise(grayscale, sigma=10, seed=1)
        self.assertEqual(result.shape, (10, 20))

    def test_rejects_empty_image(self):
        with self.assertRaises(ValueError):
            add_gaussian_noise(np.array([], dtype=np.uint8))

    def test_rejects_negative_sigma(self):
        with self.assertRaises(ValueError):
            add_gaussian_noise(make_image(), sigma=-1)
