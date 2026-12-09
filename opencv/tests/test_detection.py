import unittest

import numpy as np

from opencv.detection.face import DEFAULT_CASCADE_PATH, detect_faces, draw_faces


def make_image(width=100, height=100):
    return np.zeros((height, width, 3), dtype=np.uint8)


class FaceDetectionTests(unittest.TestCase):
    def test_cascade_model_file_exists(self):
        self.assertTrue(DEFAULT_CASCADE_PATH.exists())

    def test_blank_image_returns_empty_boxes(self):
        faces = detect_faces(make_image())
        self.assertEqual(faces.shape, (0, 4))

    def test_returns_n_by_4_array(self):
        faces = detect_faces(make_image())
        self.assertEqual(faces.ndim, 2)
        self.assertEqual(faces.shape[1], 4)

    def test_draw_faces_draws_box(self):
        result = draw_faces(make_image(), np.array([[10, 10, 30, 30]]))
        self.assertTrue(np.any(result != 0))

    def test_draw_faces_promotes_grayscale(self):
        grayscale = np.zeros((100, 100), dtype=np.uint8)
        result = draw_faces(grayscale, np.array([[10, 10, 30, 30]]))
        self.assertEqual(result.shape, (100, 100, 3))

    def test_rejects_empty_image(self):
        with self.assertRaises(ValueError):
            detect_faces(np.array([], dtype=np.uint8))

    def test_rejects_invalid_scale_factor(self):
        with self.assertRaises(ValueError):
            detect_faces(make_image(), scale_factor=1.0)

    def test_rejects_negative_min_neighbors(self):
        with self.assertRaises(ValueError):
            detect_faces(make_image(), min_neighbors=-1)

    def test_rejects_non_positive_min_size(self):
        with self.assertRaises(ValueError):
            detect_faces(make_image(), min_size=0)

    def test_rejects_missing_cascade(self):
        with self.assertRaises(RuntimeError):
            detect_faces(make_image(), cascade_path="/does/not/exist.xml")

    def test_draw_faces_rejects_invalid_thickness(self):
        with self.assertRaises(ValueError):
            draw_faces(
                make_image(),
                np.empty((0, 4), dtype=int),
                thickness=0,
            )
