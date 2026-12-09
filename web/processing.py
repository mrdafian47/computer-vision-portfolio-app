"""Processing orchestration for the web layer.

Each processor validates browser-submitted parameters, calls the matching
function in the root-level ``opencv`` package, and returns a displayable
result. Algorithm code stays out of this module.
"""

from __future__ import annotations

from dataclasses import dataclass

import cv2
import numpy as np
from django.conf import settings

from opencv.basic.color_space import convert_color_space
from opencv.basic.resize import resize_image
from opencv.contour.detection import detect_contours, draw_contours
from opencv.detection.face import detect_faces, draw_faces
from opencv.enhancement.clahe import apply_clahe
from opencv.feature_matching.orb import detect_and_match_orb, draw_orb_matches
from opencv.filter.gaussian import gaussian_blur
from opencv.histogram.grayscale import render_grayscale_histogram
from opencv.morphology.operations import apply_morphology
from opencv.noise.gaussian import add_gaussian_noise
from opencv.transformation.scaling import scale_image

from .imaging import ImageValidationError, validate_dimensions
from .validation import (
    ParameterValidationError,
    validate_choice,
    validate_float,
    validate_int,
    validate_odd_int,
)

RESIZE_INTERPOLATIONS = ("nearest", "linear", "area", "cubic")
SCALING_INTERPOLATIONS = ("nearest", "linear", "cubic")
COLOR_SPACE_TARGETS = ("grayscale", "rgb", "hsv", "lab")


@dataclass(frozen=True)
class ProcessingOutcome:
    """A processed image plus optional explanatory text."""

    image: np.ndarray
    caption: str = ""


def process_resize(images, data) -> ProcessingOutcome:
    """Resize an image to explicit or aspect-preserving dimensions."""
    image = images["image"]
    width_raw = (data.get("width") or "").strip()
    height_raw = (data.get("height") or "").strip()

    if not width_raw and not height_raw:
        raise ParameterValidationError(
            "Provide a target width, a target height, or both."
        )

    width = (
        validate_int(
            width_raw,
            name="Width",
            minimum=1,
            maximum=settings.MAX_IMAGE_WIDTH,
        )
        if width_raw
        else None
    )
    height = (
        validate_int(
            height_raw,
            name="Height",
            minimum=1,
            maximum=settings.MAX_IMAGE_HEIGHT,
        )
        if height_raw
        else None
    )
    interpolation = validate_choice(
        (data.get("interpolation") or "linear").lower(),
        name="Interpolation",
        allowed=RESIZE_INTERPOLATIONS,
    )

    source_height, source_width = image.shape[:2]
    if width is None:
        width = max(1, round(source_width * height / source_height))
    elif height is None:
        height = max(1, round(source_height * width / source_width))

    try:
        validate_dimensions(width, height)
    except ImageValidationError as exc:
        raise ParameterValidationError(str(exc)) from exc

    resized = resize_image(
        image,
        width=width,
        height=height,
        interpolation=interpolation,
    )
    return ProcessingOutcome(
        image=resized,
        caption=f"Resized from {source_width}x{source_height} to {width}x{height} px.",
    )


def process_color_space(images, data) -> ProcessingOutcome:
    """Convert an image to the selected color space for inspection."""
    image = images["image"]
    target = validate_choice(
        (data.get("target") or "grayscale").lower(),
        name="Target color space",
        allowed=COLOR_SPACE_TARGETS,
    )
    converted = convert_color_space(image, target)

    if target == "grayscale":
        display = converted
        caption = "Converted to grayscale (single channel)."
    elif target == "rgb":
        display = cv2.cvtColor(converted, cv2.COLOR_RGB2BGR)
        caption = "Converted to RGB channel order (displayed correctly)."
    elif target == "hsv":
        display = converted
        caption = (
            "HSV data shown as false color: H is blue, S is green, V is red."
        )
    else:
        display = converted
        caption = (
            "LAB data shown as false color: L is blue, a is green, b is red."
        )

    return ProcessingOutcome(image=display, caption=caption)


def process_scaling(images, data) -> ProcessingOutcome:
    """Scale an image by validated horizontal and vertical factors."""
    image = images["image"]
    fx = validate_float(
        data.get("fx") or "1.0",
        name="Horizontal scale",
        minimum=0.1,
        maximum=4.0,
    )
    fy = validate_float(
        data.get("fy") or "1.0",
        name="Vertical scale",
        minimum=0.1,
        maximum=4.0,
    )
    interpolation = validate_choice(
        (data.get("interpolation") or "linear").lower(),
        name="Interpolation",
        allowed=SCALING_INTERPOLATIONS,
    )

    source_height, source_width = image.shape[:2]
    width = max(1, round(source_width * fx))
    height = max(1, round(source_height * fy))

    try:
        validate_dimensions(width, height)
    except ImageValidationError as exc:
        raise ParameterValidationError(str(exc)) from exc

    scaled = scale_image(
        image,
        fx=fx,
        fy=fy,
        interpolation=interpolation,
    )
    return ProcessingOutcome(
        image=scaled,
        caption=(
            f"Scaled by {fx:g}x horizontally and {fy:g}x vertically "
            f"({source_width}x{source_height} to {width}x{height} px)."
        ),
    )


def process_gaussian_filter(images, data) -> ProcessingOutcome:
    """Apply Gaussian smoothing with a validated kernel and sigma."""
    image = images["image"]
    kernel_size = validate_odd_int(
        data.get("kernel_size") or "5",
        name="Kernel size",
        minimum=1,
        maximum=31,
    )
    sigma = validate_float(
        data.get("sigma") or "0",
        name="Sigma",
        minimum=0,
        maximum=10,
    )

    blurred = gaussian_blur(image, kernel_size=kernel_size, sigma=sigma)
    sigma_label = f"{sigma:g}" if sigma else "auto"
    return ProcessingOutcome(
        image=blurred,
        caption=(
            f"Gaussian blur with a {kernel_size}x{kernel_size} kernel "
            f"and sigma {sigma_label}."
        ),
    )


def process_clahe(images, data) -> ProcessingOutcome:
    """Apply CLAHE with a validated clip limit and tile grid."""
    image = images["image"]
    clip_limit = validate_float(
        data.get("clip_limit") or "2.0",
        name="Clip limit",
        minimum=1.0,
        maximum=10.0,
    )
    tile_grid_size = validate_int(
        data.get("tile_grid_size") or "8",
        name="Tile grid size",
        minimum=1,
        maximum=16,
    )

    enhanced = apply_clahe(
        image,
        clip_limit=clip_limit,
        tile_grid_size=tile_grid_size,
    )
    return ProcessingOutcome(
        image=enhanced,
        caption=(
            f"CLAHE with clip limit {clip_limit:g} and a "
            f"{tile_grid_size}x{tile_grid_size} tile grid, applied to "
            "the luminance channel."
        ),
    )


def process_gaussian_noise(images, data) -> ProcessingOutcome:
    """Add Gaussian noise with a validated mean and sigma."""
    image = images["image"]
    mean = validate_float(
        data.get("mean") or "0",
        name="Mean",
        minimum=-50,
        maximum=50,
    )
    sigma = validate_float(
        data.get("sigma") or "25",
        name="Sigma",
        minimum=0,
        maximum=100,
    )

    noisy = add_gaussian_noise(image, mean=mean, sigma=sigma)
    return ProcessingOutcome(
        image=noisy,
        caption=f"Gaussian noise with mean {mean:g} and sigma {sigma:g}.",
    )


def process_grayscale_histogram(images, data) -> ProcessingOutcome:
    """Render a grayscale histogram chart with a validated bin count."""
    image = images["image"]
    bins = validate_int(
        data.get("bins") or "256",
        name="Bins",
        minimum=16,
        maximum=256,
    )

    chart = render_grayscale_histogram(image, bins=bins)
    return ProcessingOutcome(
        image=chart,
        caption=(
            f"Grayscale histogram with {bins} bins. "
            "X is pixel intensity (0-255), Y is frequency."
        ),
    )


def process_morphology(images, data) -> ProcessingOutcome:
    """Apply a validated morphological operation."""
    image = images["image"]
    operation = validate_choice(
        (data.get("operation") or "Open").lower(),
        name="Operation",
        allowed=("erode", "dilate", "open", "close"),
    )
    kernel_shape = validate_choice(
        (data.get("kernel_shape") or "Rectangle").lower(),
        name="Kernel shape",
        allowed=("rectangle", "ellipse", "cross"),
    )
    kernel_size = validate_odd_int(
        data.get("kernel_size") or "5",
        name="Kernel size",
        minimum=1,
        maximum=31,
    )
    iterations = validate_int(
        data.get("iterations") or "1",
        name="Iterations",
        minimum=1,
        maximum=10,
    )

    morphed = apply_morphology(
        image,
        operation=operation,
        kernel_shape=kernel_shape,
        kernel_size=kernel_size,
        iterations=iterations,
    )
    return ProcessingOutcome(
        image=morphed,
        caption=(
            f"{operation.capitalize()} with a {kernel_size}x{kernel_size} "
            f"{kernel_shape} kernel, {iterations} iteration(s)."
        ),
    )


def process_contour_detection(images, data) -> ProcessingOutcome:
    """Detect and draw contours with validated parameters."""
    image = images["image"]
    threshold = validate_int(
        data.get("threshold") or "127",
        name="Threshold",
        minimum=0,
        maximum=255,
    )
    retrieval = validate_choice(
        (data.get("retrieval") or "External").lower(),
        name="Retrieval mode",
        allowed=("external", "list", "tree"),
    )
    min_area = validate_int(
        data.get("min_area") or "0",
        name="Minimum area",
        minimum=0,
        maximum=100000,
    )

    contours = detect_contours(
        image,
        threshold=threshold,
        retrieval=retrieval,
        min_area=min_area,
    )
    annotated = draw_contours(image, contours)

    return ProcessingOutcome(
        image=annotated,
        caption=(
            f"Detected {len(contours)} contour(s) with threshold "
            f"{threshold}, {retrieval} retrieval, and minimum area "
            f"{min_area} px."
        ),
    )


def process_face_detection(images, data) -> ProcessingOutcome:
    """Detect and outline faces with validated Haar cascade parameters."""
    image = images["image"]
    scale_factor = validate_float(
        data.get("scale_factor") or "1.1",
        name="Scale factor",
        minimum=1.01,
        maximum=2.0,
    )
    min_neighbors = validate_int(
        data.get("min_neighbors") or "5",
        name="Min neighbors",
        minimum=1,
        maximum=10,
    )
    min_size = validate_int(
        data.get("min_size") or "30",
        name="Min size",
        minimum=10,
        maximum=1000,
    )

    faces = detect_faces(
        image,
        scale_factor=scale_factor,
        min_neighbors=min_neighbors,
        min_size=min_size,
    )
    annotated = draw_faces(image, faces)

    if len(faces):
        caption = (
            f"Detected {len(faces)} face(s) with scale factor "
            f"{scale_factor:g}, min neighbors {min_neighbors}, and "
            f"min size {min_size} px."
        )
    else:
        caption = (
            "No faces detected. Try a clear, front-facing photo or lower "
            "the minimum neighbors."
        )

    return ProcessingOutcome(image=annotated, caption=caption)


def process_orb(images, data) -> ProcessingOutcome:
    """Match ORB features between the reference and query images."""
    n_features = validate_int(
        data.get("n_features") or "500",
        name="Max features",
        minimum=100,
        maximum=5000,
    )
    ratio = validate_float(
        data.get("ratio") or "0.75",
        name="Ratio test",
        minimum=0.5,
        maximum=0.9,
    )

    keypoints_reference, keypoints_query, matches = detect_and_match_orb(
        images["reference_image"],
        images["query_image"],
        n_features=n_features,
        ratio=ratio,
    )
    visualization = draw_orb_matches(
        images["reference_image"],
        images["query_image"],
        keypoints_reference,
        keypoints_query,
        matches,
    )

    if matches:
        caption = (
            f"Matched {len(matches)} ORB feature(s) between the reference "
            "and query images."
        )
    else:
        caption = (
            "No matching ORB features found. Try two images that share "
            "visible content."
        )

    return ProcessingOutcome(image=visualization, caption=caption)


PROCESSORS = {
    ("basic", "resize"): process_resize,
    ("basic", "color-space-conversion"): process_color_space,
    ("transformation", "scaling"): process_scaling,
    ("filter", "gaussian-filter"): process_gaussian_filter,
    ("enhancement", "clahe"): process_clahe,
    ("noise", "gaussian-noise"): process_gaussian_noise,
    ("histogram", "grayscale-histogram"): process_grayscale_histogram,
    ("morphology", "morphology-operations"): process_morphology,
    ("contour", "contour-detection"): process_contour_detection,
    ("detection", "face"): process_face_detection,
    ("feature-matching", "orb"): process_orb,
}
