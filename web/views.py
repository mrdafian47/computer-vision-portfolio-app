from django.shortcuts import render

LANDING_CATEGORIES = [
    {
        "name": "Basic",
        "slug": "basic",
        "features": [
            {
                "name": "Resize",
                "icon": "RSZ",
                "description": "Scale images to target dimensions.",
            },
            {
                "name": "Color Space Conversion",
                "icon": "CSC",
                "description": "Convert between RGB, Grayscale, HSV, and other color spaces.",
            },
        ],
    },
    {
        "name": "Contour",
        "slug": "contour",
        "features": [
            {
                "name": "Contour Detection",
                "icon": "CND",
                "description": "Find object boundaries and connected contours.",
            },
            {
                "name": "Contour Drawing",
                "icon": "CNW",
                "description": "Overlay detected contours onto an image.",
            },
        ],
    },
    {
        "name": "Detection",
        "slug": "detection",
        "features": [
            {
                "name": "Face",
                "icon": "FAC",
                "description": "Detect human faces using Haar cascades.",
            },
            {
                "name": "Eye",
                "icon": "EYE",
                "description": "Locate eyes within an image.",
            },
            {
                "name": "Smile",
                "icon": "SML",
                "description": "Detect smiles in facial regions.",
            },
            {
                "name": "Eyeglasses",
                "icon": "GLS",
                "description": "Detect eyeglasses on faces.",
            },
            {
                "name": "Full Body",
                "icon": "BDY",
                "description": "Detect full human bodies in scenes.",
            },
        ],
    },
    {
        "name": "Enhancement",
        "slug": "enhancement",
        "features": [
            {
                "name": "CLAHE",
                "icon": "CLA",
                "description": "Contrast Limited Adaptive Histogram Equalization.",
            },
            {
                "name": "Equalization",
                "icon": "EQU",
                "description": "Improve global contrast using histogram equalization.",
            },
            {
                "name": "Sharpening",
                "icon": "SHP",
                "description": "Enhance edges and fine image details.",
            },
        ],
    },
    {
        "name": "Feature Matching",
        "slug": "feature-matching",
        "features": [
            {
                "name": "ORB",
                "icon": "ORB",
                "description": "Fast oriented keypoint detection and matching.",
            },
            {
                "name": "SIFT",
                "icon": "SFT",
                "description": "Scale-invariant keypoint detection and matching.",
            },
        ],
    },
    {
        "name": "Filter",
        "slug": "filter",
        "features": [
            {
                "name": "Mean Filter",
                "icon": "MEN",
                "description": "Smooth images using neighborhood averaging.",
            },
            {
                "name": "Gaussian Filter",
                "icon": "GAU",
                "description": "Blur images with a Gaussian kernel.",
            },
            {
                "name": "Median Filter",
                "icon": "MED",
                "description": "Reduce salt-and-pepper noise while preserving edges.",
            },
            {
                "name": "Bilateral Filter",
                "icon": "BIL",
                "description": "Smooth surfaces while keeping edges sharp.",
            },
        ],
    },
    {
        "name": "Histogram",
        "slug": "histogram",
        "features": [
            {
                "name": "Grayscale Histogram",
                "icon": "GHM",
                "description": "Inspect grayscale pixel intensity distribution.",
            },
            {
                "name": "Color Histogram",
                "icon": "CHM",
                "description": "Inspect RGB channel intensity distributions.",
            },
        ],
    },
    {
        "name": "Morphology",
        "slug": "morphology",
        "features": [
            {
                "name": "Morphology Operations",
                "icon": "MRP",
                "description": "Apply erosion, dilation, opening, and closing.",
            },
        ],
    },
    {
        "name": "Noise",
        "slug": "noise",
        "features": [
            {
                "name": "Gaussian Noise",
                "icon": "GNS",
                "description": "Add controlled Gaussian random noise.",
            },
            {
                "name": "Salt & Pepper Noise",
                "icon": "SPN",
                "description": "Add impulse black-and-white pixel noise.",
            },
            {
                "name": "Poisson Noise",
                "icon": "PSN",
                "description": "Simulate shot noise based on Poisson distribution.",
            },
        ],
    },
    {
        "name": "Transformation",
        "slug": "transformation",
        "features": [
            {
                "name": "Scaling",
                "icon": "SCL",
                "description": "Resize images by horizontal and vertical scale factors.",
            },
            {
                "name": "Rotation",
                "icon": "ROT",
                "description": "Rotate images around a center point.",
            },
            {
                "name": "Translation",
                "icon": "TRN",
                "description": "Shift images along the X and Y axes.",
            },
        ],
    },
]


def index(request):
    """Render the Computer Vision portfolio landing page mockup."""
    return render(request, "web/index.html", {"categories": LANDING_CATEGORIES})
