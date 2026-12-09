import unittest

import numpy as np

from opencv.contour.detection import detect_contours, draw_contours


def make_square_image():
    image = np.zeros((100, 100), dtype=np.uint8)
    image[20:50, 20:50] = 255
    return image


class DetectContoursTests(unittest.TestCase):
    def test_finds_square(self):
        contours = detect_contours(make_square_image())
        self.assertEqual(len(contours), 1)

    def test_threshold_affects_result(self):
        image = np.zeros((50, 50), dtype=np.uint8)
        image[10:40, 10:40] = 100
        self.assertEqual(len(detect_contours(image, threshold=150)), 0)
        self.assertEqual(len(detect_contours(image, threshold=50)), 1)

    def test_min_area_filters_small_contours(self):
        image = make_square_image()
        image[80:82, 80:82] = 255
        self.assertEqual(len(detect_contours(image, min_area=0)), 2)
        self.assertEqual(len(detect_contours(image, min_area=10)), 1)

    def test_color_image_is_supported(self):
        color = np.dstack([make_square_image()] * 3)
        self.assertEqual(len(detect_contours(color)), 1)

    def test_all_retrieval_modes_are_accepted(self):
        for mode in ("external", "list", "tree"):
            with self.subTest(mode=mode):
                self.assertGreaterEqual(len(detect_contours(make_square_image(), retrieval=mode)), 1)

    def test_rejects_empty_image(self):
        with self.assertRaises(ValueError):
            detect_contours(np.array([], dtype=np.uint8))

    def test_rejects_invalid_threshold(self):
        with self.assertRaises(ValueError):
            detect_contours(make_square_image(), threshold=-1)
        with self.assertRaises(ValueError):
            detect_contours(make_square_image(), threshold=256)

    def test_rejects_unknown_retrieval(self):
        with self.assertRaises(ValueError):
            detect_contours(make_square_image(), retrieval="bogus")

    def test_rejects_negative_min_area(self):
        with self.assertRaises(ValueError):
            detect_contours(make_square_image(), min_area=-1)


class DrawContoursTests(unittest.TestCase):
    def test_draws_outline_on_color_image(self):
        image = make_square_image()
        contours = detect_contours(image)
        canvas = np.zeros((100, 100, 3), dtype=np.uint8)
        result = draw_contours(canvas, contours, color=(0, 255, 0))
        self.assertTrue(np.any(result != 0))

    def test_promotes_grayscale_input_to_bgr(self):
        image = make_square_image()
        result = draw_contours(image, detect_contours(image))
        self.assertEqual(result.shape, (100, 100, 3))

    def test_rejects_empty_image(self):
        with self.assertRaises(ValueError):
            draw_contours(np.array([], dtype=np.uint8), [])

    def test_rejects_invalid_thickness(self):
        with self.assertRaises(ValueError):
            draw_contours(make_square_image(), [], thickness=0)
