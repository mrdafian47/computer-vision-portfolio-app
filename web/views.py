import logging

from django.http import Http404
from django.shortcuts import render
from django.utils import timezone
from django.views.decorators.http import require_POST

from .catalog import CATEGORIES
from .imaging import ImageValidationError, decode_image_upload, png_data_uri
from .processing import PROCESSORS
from .validation import ParameterValidationError

logger = logging.getLogger(__name__)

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
    """Render a feature page with its upload form and parameter controls."""
    category = _get_category(category_slug)
    feature = _get_feature(category, feature_slug)
    return render(
        request,
        "web/feature.html",
        {"category": category, "feature": feature},
    )


@require_POST
def process_feature(request, category_slug, feature_slug):
    """Validate an upload, run the feature's processor, and render the result."""
    category = _get_category(category_slug)
    feature = _get_feature(category, feature_slug)

    processor = (
        PROCESSORS.get((category_slug, feature_slug))
        if feature.get("implemented")
        else None
    )
    if processor is None:
        raise Http404("Feature is not available for processing yet")

    values = {
        param["name"]: request.POST.get(param["name"], "")
        for param in feature["params"]
    }
    errors = {}
    result = None
    status = 200

    images = {}
    for input_spec in feature["inputs"]:
        try:
            decoded = decode_image_upload(
                request.FILES.get(input_spec["name"])
            )
        except ImageValidationError as exc:
            errors[input_spec["name"]] = f"{input_spec['label']}: {exc}"
        else:
            images[input_spec["name"]] = decoded.array

    if not errors:
        try:
            outcome = processor(images, request.POST)
        except ParameterValidationError as exc:
            errors["params"] = str(exc)
        except Exception:
            logger.exception(
                "Unexpected error while processing %s/%s",
                category_slug,
                feature_slug,
            )
            errors["processing"] = (
                "Something went wrong while processing the image. "
                "Please try again."
            )
            status = 500
        else:
            result = {
                "original_images": [
                    {
                        "label": input_spec["label"],
                        "uri": png_data_uri(images[input_spec["name"]]),
                    }
                    for input_spec in feature["inputs"]
                ],
                "processed_uri": png_data_uri(outcome.image),
                "download_name": (
                    f"{feature_slug}-{timezone.now():%Y%m%d-%H%M%S}.png"
                ),
                "caption": outcome.caption,
            }

    if errors and status == 200:
        status = 400

    return render(
        request,
        "web/feature.html",
        {
            "category": category,
            "feature": feature,
            "values": values,
            "errors": errors,
            "result": result,
        },
        status=status,
    )
