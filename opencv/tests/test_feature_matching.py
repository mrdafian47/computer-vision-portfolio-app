import unittest

import numpy as np

from opencv.feature_matching.orb import detect_and_match_orb, draw_orb_matches


def make_texture(width=160, height=120, seed=0):
    rng = np.random.default_rng(seed)
    return rng.integers(0, 256, size=(height, width, 3), dtype=np.uint8)


class OrbMatchingTests(unittest.TestCase):
    def test_identical_images_produce_matches(self):
        image = make_texture()
        keypoints_reference, keypoints_query, matches = detect_and_match_orb(
            image, image.copy()
        )
        self.assertGreater(len(keypoints_reference), 0)
        self.assertGreater(len(keypoints_query), 0)
        self.assertGreater(len(matches), 0)

    def test_blank_images_produce_no_matches(self):
        blank = np.zeros((100, 100, 3), dtype=np.uint8)
        _, _, matches = detect_and_match_orb(blank, blank)
        self.assertEqual(matches, [])

    def test_rejects_empty_reference(self):
        with self.assertRaises(ValueError):
            detect_and_match_orb(np.array([], dtype=np.uint8), make_texture())

    def test_rejects_empty_query(self):
        with self.assertRaises(ValueError):
            detect_and_match_orb(make_texture(), np.array([], dtype=np.uint8))

    def test_rejects_invalid_n_features(self):
        with self.assertRaises(ValueError):
            detect_and_match_orb(make_texture(), make_texture(), n_features=0)

    def test_rejects_invalid_ratio(self):
        for ratio in (0, 1, 1.5):
            with self.subTest(ratio=ratio):
                with self.assertRaises(ValueError):
                    detect_and_match_orb(
                        make_texture(), make_texture(), ratio=ratio
                    )

    def test_draw_returns_side_by_side_image(self):
        reference = make_texture()
        query = make_texture(seed=1)
        keypoints_reference, keypoints_query, matches = detect_and_match_orb(
            reference, query
        )
        canvas = draw_orb_matches(
            reference, query, keypoints_reference, keypoints_query, matches
        )
        self.assertEqual(canvas.ndim, 3)
        self.assertEqual(canvas.shape[0], max(reference.shape[0], query.shape[0]))
        self.assertEqual(canvas.shape[1], reference.shape[1] + query.shape[1])

    def test_draw_rejects_empty_image(self):
        with self.assertRaises(ValueError):
            draw_orb_matches(
                np.array([], dtype=np.uint8),
                make_texture(),
                [],
                [],
                [],
            )

    def test_draw_rejects_invalid_max_matches(self):
        image = make_texture()
        with self.assertRaises(ValueError):
            draw_orb_matches(image, image, [], [], [], max_matches=0)
