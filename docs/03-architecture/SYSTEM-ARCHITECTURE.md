# System Architecture

## Architecture style

A small server-rendered Django application with a separated
computer-vision domain package.

## Logical layers

1.  **Presentation:** Django Templates, Tailwind CSS, vanilla
    JavaScript.
2.  **Web/application:** Django URLs, views, forms/validators, request
    orchestration.
3.  **Computer vision:** Independent Python modules under `opencv/`.
4.  **Runtime resources:** In-memory arrays/buffers and secure temporary
    files only when needed.
5.  **Framework persistence:** SQLite for Django infrastructure; no
    image/result history in MVP.

## Request lifecycle

1.  Browser submits an image and parameters.
2.  Django enforces request and upload limits.
3.  Application validates decoded image content and parameters.
4.  Image data is converted to the array/color representation expected
    by the algorithm.
5.  The selected OpenCV function runs.
6.  Output is encoded into a browser-compatible image format.
7.  Django returns the output with appropriate response and cache
    headers.
8.  Temporary resources are released or deleted.

## Package boundaries

### `core/`

Django settings, root URLs, ASGI, and WSGI.

### `web/`

Views, URLs, templates, static assets, request validation, and response
orchestration.

### `opencv/`

Pure/reusable computer-vision functions. Avoid Django imports and GUI
operations.

### `docs/`

Product and engineering documentation.

## Image representation

OpenCV commonly decodes color images as BGR arrays. Make channel order
explicit at module boundaries. Convert to RGB only when required by a
renderer or library that expects RGB. Grayscale operations should use a
documented single-channel representation.

## Processing and memory

-   Prefer in-memory processing.
-   Avoid unnecessary copies of large arrays.
-   Apply image dimension/pixel-count limits before expensive
    operations.
-   Set deployment-specific request timeouts and worker memory limits.
-   Do not use desktop GUI functions.

## Security and privacy

-   Server-side validation is authoritative.
-   Enforce Django CSRF protection for form submissions.
-   Do not trust uploaded filenames or MIME headers.
-   Do not persist image data.
-   Clean temporary resources in `finally` blocks.
-   Avoid caching image responses.
-   Do not log image contents.

## Deferred architecture

Celery, Redis, Docker, object storage, a separate API, and cloud
deployment are intentionally deferred. Revisit only when measured
requirements justify them.
