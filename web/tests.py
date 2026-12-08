from django.test import TestCase
from django.urls import reverse

from .views import LANDING_CATEGORIES


class LandingPageTests(TestCase):
    def test_categories_are_sorted_ascending(self):
        names = [category["name"] for category in LANDING_CATEGORIES]
        self.assertEqual(names, sorted(names))

    def test_landing_page_renders_categories_and_features(self):
        response = self.client.get(reverse("web:index"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Computer Vision Portfolio")
        for category in (
            "Basic",
            "Contour",
            "Detection",
            "Enhancement",
            "Feature Matching",
            "Filter",
            "Histogram",
            "Morphology",
            "Noise",
            "Transformation",
        ):
            self.assertContains(response, category)
