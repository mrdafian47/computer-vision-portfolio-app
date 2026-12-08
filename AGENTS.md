# AGENTS.md

## Project mission

Build a beginner-friendly Computer Vision portfolio web application
using Python 3, Django, OpenCV, and NumPy. The application demonstrates
image-processing techniques through a simple browser interface.

This repository is an MVP. Favor clarity, maintainability, and a small
dependency footprint over premature infrastructure.

## Read before working

1.  Read `README.md` for setup, commands, and project scope.
2.  Read `DESIGN.md` for architecture, UX, privacy, and implementation
    constraints.
3.  Check the existing code before changing it. Preserve established
    conventions unless there is a clear reason to change them.
4.  If requirements conflict, ask the project owner rather than silently
    inventing a product decision.

## Technology decisions

-   Python 3 with a project-local `venv/`.
-   Django for HTTP handling, routing, templates, and configuration.
-   Django Templates, HTML, Tailwind CSS, and vanilla JavaScript for the
    frontend.
-   OpenCV (`opencv-python-headless`) and NumPy for image processing.
-   Pillow may be used for image validation and format handling.
-   SQLite is the initial development database.
-   No user accounts or authentication in the MVP.
-   No Celery, Redis, Docker, or cloud-specific infrastructure in the
    MVP.

## Architecture rules

-   Keep computer-vision algorithms in the root-level `opencv/` Python
    package, not inside Django views.
-   Keep Django request/response and orchestration code in `web/`.
-   Keep project configuration in `core/`.
-   Algorithm modules should expose small, reusable Python functions.
    They should accept decoded image data / NumPy arrays and return
    processed data or clearly documented results.
-   Do not call `cv2.imshow()`, `cv2.waitKey()`, or other desktop GUI
    functions in server code.
-   Views should validate requests, call the relevant algorithm, and
    return a response. Avoid embedding image-processing logic in views.
-   Keep algorithm-specific parameters explicit, validated, and
    documented.
-   Use clear names and type hints where practical.

## MVP feature scope

The application has these categories:

1.  Basic
2.  Contour
3.  Detection
4.  Enhancement
5.  Feature Matching
6.  Filter
7.  Histogram
8.  Morphology
9.  Noise
10. Transformation

Implement one representative algorithm per category first. The initial
proposed selection is:

  Category           Initial algorithm
  ------------------ -----------------------------
  Basic              Image resize
  Contour            Contour detection
  Detection          Haar Cascade face detection
  Enhancement        CLAHE
  Feature Matching   ORB feature matching
  Filter             Gaussian blur
  Histogram          Grayscale histogram
  Morphology         Morphological operations
  Noise              Gaussian noise
  Transformation     Image scaling

Treat this list as the MVP starting scope. Do not add every originally
brainstormed algorithm unless requested.

ORB matching needs two images. The proposed workflow is reference
image + query image, but this detail was not explicitly confirmed by the
project owner. Keep it configurable and ask before locking the UI/API
contract.

## Upload, validation, and privacy requirements

-   Maximum upload size: 2 MiB (2,097,152 bytes). Enforce this on the
    server; frontend checks are only a convenience.
-   Accept JPEG and PNG only.
-   Never trust the filename, extension, or browser-provided MIME type
    as proof of image content.
-   Decode and validate image content. Reject corrupt, unsupported, or
    empty uploads with a useful error.
-   Enforce a configurable maximum image width, height, and total pixel
    count to reduce memory-exhaustion risk. The MVP defaults are 4096 px
    width, 4096 px height, and 8,000,000 pixels, configured in
    `core/settings.py`.
-   Validate all algorithm parameters server-side, including kernel
    sizes, thresholds, scale factors, and morphology settings.
-   Generate server-side temporary filenames. Do not use user-supplied
    paths.
-   Do not persist uploaded images or processed outputs as application
    records.
-   Prefer in-memory processing. If disk-backed temporary files are
    necessary, use secure temporary-file APIs and guarantee cleanup in
    `finally` blocks, including error paths.
-   Do not log image bytes, image contents, or sensitive upload
    metadata.
-   Do not claim that uploads are never stored anywhere: request bodies
    may pass through server memory, proxies, or hosting infrastructure.
    Explain the actual application behavior accurately.
-   Return the processed result to the browser. Use browser Blob/object
    URLs for preview and revoke them when no longer needed.
-   Provide a download action for the processed image.
-   Avoid caching private image responses. Set appropriate cache
    headers, such as `Cache-Control: no-store`, where applicable.

## Frontend and UX

-   Use Django Templates with a shared base template.
-   Use Tailwind CSS for styling and vanilla JavaScript for upload
    previews and interactions.
-   Provide a homepage with clickable category cards and a
    category/algorithm processing page.
-   Show the original and processed images side by side on wide screens
    and stacked on narrow screens.
-   Include clear upload constraints, validation feedback, processing
    state, and error messages.
-   Provide a download link/button only when a valid processed result
    exists.
-   Ensure keyboard accessibility, visible focus states, labels, and
    useful alternative text.
-   Do not require JavaScript for basic navigation or server-side form
    submission.

## Dependencies and environment

-   Keep dependencies in `requirements.txt`.
-   Whenever a Python dependency is added, removed, or upgraded, update
    `requirements.txt` in the same change.
-   Prefer pinned, tested versions for reproducible setup. Do not invent
    version numbers; use versions verified in the active environment.
-   Use `opencv-python-headless`, not `opencv-python`, for a headless
    server environment unless a documented requirement changes.
-   Do not commit the virtual environment, local database, uploaded
    images, generated outputs, secrets, or local environment files.
-   Never commit credentials or production `SECRET_KEY` values.

## Testing expectations

Add tests for: - Upload size boundary and oversized uploads. -
Unsupported formats, invalid bytes, and corrupt images. - Image
dimension / pixel-count limits. - Valid and invalid algorithm
parameters. - Each algorithm's output shape, dtype, and basic expected
behavior. - ORB matching with missing or unsuitable images. -
Temporary-file cleanup after both success and failure. - Download
response content type and filename. - Main page and processing
endpoints.

Use small generated test images where possible; avoid depending on
private or copyrighted sample images.

## Code quality

-   Keep functions focused and modules cohesive.
-   Handle expected user errors gracefully; do not expose tracebacks or
    internal paths to users.
-   Do not swallow unexpected exceptions silently. Log a concise
    server-side diagnostic without image contents or secrets.
-   Avoid unnecessary abstractions and dependencies.
-   Update `README.md` when setup, commands, dependencies, or
    user-facing behavior changes.
-   Update `DESIGN.md` when architecture or product decisions change.
-   Keep this file aligned with the actual project conventions.

## Definition of done

A change is complete when: 1. It meets the requested behavior and
preserves the architecture above. 2. Input validation and error paths
are handled. 3. Relevant tests pass. 4. `requirements.txt` and
documentation are updated when needed. 5. No temporary uploads/results,
secrets, database files, or virtual-environment files are accidentally
committed.
