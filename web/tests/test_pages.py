from django.test import TestCase
from django.urls import reverse

from ..catalog import CATEGORIES
from ..views import LANDING_CATEGORIES


class LandingPageTests(TestCase):
    def test_categories_are_sorted_ascending(self):
        names = [category["name"] for category in LANDING_CATEGORIES]
        self.assertEqual(names, sorted(names))

    def test_landing_page_renders_categories_and_features(self):
        response = self.client.get(reverse("web:index"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Computer Vision Portfolio")
        for category in CATEGORIES:
            self.assertContains(response, category["name"], html=True)
            for feature in category["features"]:
                self.assertContains(response, feature["name"], html=True)


class CategoryPageTests(TestCase):
    def test_every_category_page_renders(self):
        for category in CATEGORIES:
            with self.subTest(category=category["slug"]):
                response = self.client.get(
                    reverse("web:category", args=[category["slug"]])
                )
                self.assertEqual(response.status_code, 200)
                self.assertContains(response, category["name"], html=True)
                for feature in category["features"]:
                    self.assertContains(response, feature["name"], html=True)

    def test_unknown_category_returns_404(self):
        response = self.client.get(
            reverse("web:category", args=["does-not-exist"])
        )
        self.assertEqual(response.status_code, 404)


class FeaturePageTests(TestCase):
    def test_every_feature_page_renders(self):
        for category in CATEGORIES:
            for feature in category["features"]:
                with self.subTest(
                    category=category["slug"], feature=feature["slug"]
                ):
                    response = self.client.get(
                        reverse(
                            "web:feature",
                            args=[category["slug"], feature["slug"]],
                        )
                    )
                    self.assertEqual(response.status_code, 200)
                    self.assertContains(response, feature["name"], html=True)
                    self.assertContains(response, category["name"], html=True)
                    self.assertContains(response, "data-preview-form")
                    self.assertContains(response, 'id="result-dialog"')

    def test_unknown_feature_returns_404(self):
        response = self.client.get(
            reverse("web:feature", args=[CATEGORIES[0]["slug"], "does-not-exist"])
        )
        self.assertEqual(response.status_code, 404)

    def test_feature_slugs_are_unique_within_category(self):
        for category in CATEGORIES:
            slugs = [feature["slug"] for feature in category["features"]]
            self.assertEqual(len(slugs), len(set(slugs)), category["slug"])

    def test_two_image_feature_renders_two_upload_fields(self):
        response = self.client.get(
            reverse("web:feature", args=["feature-matching", "orb"])
        )
        self.assertContains(response, "Reference image")
        self.assertContains(response, "Query image")

    def test_feature_page_uses_single_card_with_dialogs(self):
        response = self.client.get(
            reverse("web:feature", args=["basic", "resize"])
        )
        self.assertContains(response, 'id="progress-dialog"')
        self.assertContains(response, 'id="result-dialog"')
        self.assertContains(response, "feature-preview.js")
        self.assertNotContains(response, "<aside")

    def test_implemented_feature_shows_available_badge_and_process_action(self):
        response = self.client.get(
            reverse("web:feature", args=["basic", "resize"])
        )
        self.assertContains(response, "Available")
        self.assertContains(
            response, reverse("web:process", args=["basic", "resize"])
        )

    def test_planned_feature_shows_planned_badge(self):
        response = self.client.get(
            reverse("web:feature", args=["contour", "contour-detection"])
        )
        self.assertContains(response, "Planned")
