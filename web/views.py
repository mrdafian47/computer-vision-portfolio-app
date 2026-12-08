from django.http import Http404
from django.shortcuts import render

from .catalog import CATEGORIES

# Kept as a module-level name for templates and tests that predate the
# catalog module.
LANDING_CATEGORIES = CATEGORIES


def _get_category(category_slug):
    for category in CATEGORIES:
        if category["slug"] == category_slug:
            return category
    raise Http404("Category not found")


def _get_feature(category, feature_slug):
    for feature in category["features"]:
        if feature["slug"] == feature_slug:
            return feature
    raise Http404("Feature not found")


def index(request):
    """Render the Computer Vision portfolio landing page."""
    feature_count = sum(len(category["features"]) for category in CATEGORIES)
    return render(
        request,
        "web/index.html",
        {"categories": LANDING_CATEGORIES, "feature_count": feature_count},
    )


def category_detail(request, category_slug):
    """Render a category page listing every feature in that category."""
    category = _get_category(category_slug)
    return render(request, "web/category.html", {"category": category})


def feature_detail(request, category_slug, feature_slug):
    """Render the static UI preview for a single feature.

    Processing is not wired up yet; the page shows the intended form,
    parameter controls, and result layout.
    """
    category = _get_category(category_slug)
    feature = _get_feature(category, feature_slug)
    return render(
        request,
        "web/feature.html",
        {"category": category, "feature": feature},
    )
