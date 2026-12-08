# DESIGN.md

## 1. Product overview

**Computer Vision Portfolio App** is a small educational web application
that presents practical Computer Vision examples. Visitors select a
category, upload an image, choose any available parameters, run an
operation, compare the original and processed result, and download the
output.

The MVP is intended to demonstrate Python, OpenCV, and NumPy concepts
through an approachable web interface. It is not a production
image-hosting service.

## 2. Confirmed product decisions

  -----------------------------------------------------------------------
  Area                                Decision
  ----------------------------------- -----------------------------------
  Backend                             Django + Python 3

  Environment                         Python virtual environment (`venv`)

  Frontend                            Django Templates, HTML, CSS,
                                      vanilla JavaScript

  Styling                             Tailwind CSS

  Authentication                      None; publicly accessible

  Processing                          Server-side with Python/OpenCV

  Upload limit                        2 MB per uploaded image

  Storage                             Temporary processing only; do not
                                      retain images

  Result presentation                 Original and processed image
                                      preview

  Result export                       Download processed image

  MVP breadth                         One representative algorithm per
                                      category

  Future work                         Celery, Redis, Docker, and cloud
                                      deployment are deferred
  -----------------------------------------------------------------------

### Important interpretation of privacy

The application should not permanently save user images. Prefer
in-memory processing. If temporary disk storage is required, use secure
temporary files and delete them on every success and failure path.

The application cannot promise that image bytes never exist outside the
browser: they are sent to the server for processing and may transit
server memory, reverse proxies, or hosting infrastructure. The
UI/privacy statement must describe this accurately.

## 3. MVP algorithm selection

The following is the proposed first implementation set:

  -----------------------------------------------------------------------
  Category                Algorithm               Expected behavior
  ----------------------- ----------------------- -----------------------
  Basic                   Image Resize            Resize an image using a
                                                  validated scale or
                                                  target dimensions

  Contour                 Contour Detection       Detect and draw object
                                                  contours with validated
                                                  parameters

  Histogram               Grayscale Histogram     Calculate and render a
                                                  one-channel grayscale
                                                  histogram

  Noise                   Gaussian Noise          Add configurable
                                                  Gaussian noise using
                                                  NumPy

  Filter                  Gaussian Blur           Apply Gaussian
                                                  smoothing with
                                                  validated kernel and
                                                  sigma

  Enhancement             CLAHE                   Apply Contrast Limited
                                                  Adaptive Histogram
                                                  Equalization

  Detection               Haar Cascade            Detect faces using a
                                                  valid Haar cascade
                                                  model

  Feature Matching        ORB Matching            Detect and match ORB
                                                  descriptors between two
                                                  images

  Morphology              Morphological           Apply a selected
                          Operations              operation such as
                                                  erosion, dilation,
                                                  opening, or closing

  Transformation          Image Scaling           Resize an image by
                                                  validated horizontal and
                                                  vertical scale factors
  -----------------------------------------------------------------------

Basic implements both of its listed features (Resize and Color Space
Conversion). Every other category starts with one representative
algorithm; this is not the complete original feature wishlist.

### Feature-matching decision still to confirm

ORB feature matching requires two images for a meaningful comparison.
The recommended interface is: - Reference image - Query image

The project owner has not explicitly selected between two user-uploaded
images and one user image compared with a bundled sample. Do not
silently finalize this interaction. Ask before implementing the final
feature-matching form and endpoint contract.

## 4. Information architecture and user flow

### Main navigation

-   Home
-   Category / algorithm processing page
-   Optional About / project information section

### Main flow

1.  Visitor opens the homepage.
2.  Homepage displays the ten category cards.
3.  Visitor selects a category.
4.  The category page presents the MVP algorithm and a short
    explanation.
5.  Visitor uploads the required image(s).
6.  Visitor selects parameters, if the algorithm supports them.
7.  Visitor submits the processing form.
8.  Django validates the request and image(s).
9.  The relevant OpenCV module processes the decoded image data.
10. The response displays the original and processed images in a result
    dialog.
11. Visitor downloads the processed result.
12. Server-side temporary data is released or deleted.

For ORB, step 5 requires two images if the two-upload approach is
approved.

## 5. Proposed directory structure

``` text
computer-vision-portfolio-app/
├── venv/                         # Local Python environment; not committed
├── core/                         # Django project configuration
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
├── web/                          # Django application and presentation layer
│   ├── migrations/
│   ├── static/
│   │   └── web/
│   │       ├── css/
│   │       ├── js/
│   │       └── images/
│   ├── templates/
│   │   └── web/
│   │       ├── base.html
│   │       ├── home.html
│   │       └── processing.html
│   ├── views.py
│   ├── urls.py
│   └── ...
├── opencv/                       # Reusable computer-vision package
│   ├── __init__.py
│   ├── basic/
│   ├── contour/
│   ├── detection/
│   ├── enhancement/
│   ├── feature_matching/
│   ├── filter/
│   ├── histogram/
│   ├── morphology/
│   ├── noise/
│   └── transformation/
├── media/                        # Empty runtime/temp area only if needed
├── .gitignore
├── db.sqlite3                    # Local development database; not committed
├── manage.py
├── requirements.txt
├── README.md
└── AGENTS.md
```

Every algorithm directory should be a Python package with `__init__.py`.
Add module files as features are implemented.

## 6. Architecture and responsibilities

### `core/`

Owns Django settings, root URL configuration, ASGI, and WSGI
configuration.

### `web/`

Owns: - HTTP routes and views - Django forms or equivalent request
validation - Template rendering - Upload and parameter validation
orchestration - Calling the appropriate OpenCV function - Returning
previews and downloadable results

Views should not contain the algorithm implementation itself.

### `opencv/`

Owns reusable image-processing functions. Algorithms should: - Accept
decoded image arrays and explicit parameters. - Return processed arrays
or a documented structured result. - Avoid Django imports and HTTP
concerns. - Avoid GUI display functions such as `cv2.imshow()`. -
Validate assumptions or raise clear, documented exceptions.

### Browser

Owns: - Upload preview before submission, where useful. - Responsive
image comparison layout. - Processing feedback and validation
messages. - Download interaction for the returned processed image. -
Cleanup of browser object URLs with `URL.revokeObjectURL()` when no
longer needed.

## 7. Image handling and security

### Upload limits

-   Enforce a maximum of 2 MiB (2,097,152 bytes) per image on the
    server.
-   Enforce the limit before fully decoding the image where practical.
-   Validate the actual decoded content. Do not rely only on file
    extension or browser MIME type.
-   Accept JPEG and PNG only.
-   Reject empty, corrupt, unsupported, or malformed files.
-   Set configurable maximum width, height, and total pixel count to
    reduce memory-exhaustion risk. Configured limits: 4096 px maximum
    width, 4096 px maximum height, and 8,000,000 total pixels in
    `core/settings.py`.

### Algorithm parameter validation

Validate all parameters server-side. Examples include: - Resize scale
and target dimensions. - Gaussian blur kernel size and sigma. - Noise
strength. - CLAHE clip limit and tile grid size. - Haar cascade
thresholds and scale parameters. - Morphology operation, kernel size,
and iteration count.

Do not trust values submitted by the browser.

### Temporary processing

Preferred flow: 1. Read the uploaded content. 2. Decode to a NumPy
array. 3. Process in memory. 4. Encode the result to an appropriate
output format. 5. Return the result to the browser. 6. Release
references and buffers.

If disk-backed temporary files are necessary, use secure temporary-file
APIs and guarantee deletion in `finally` blocks. Do not use the original
filename as a filesystem path.

### Response and browser behavior

-   Return an appropriate image content type.
-   Provide a safe download filename generated by the application.
-   Use `Cache-Control: no-store` for responses containing user-provided
    image data where applicable.
-   Use browser Blob/object URLs for image previews when the response
    flow requires them.
-   Revoke object URLs when they are replaced or the page is no longer
    using them.
-   Do not persist images in the database or permanent media
    directories.

## 8. UI and interaction guidelines

-   Clean, modern, portfolio-style interface.
-   Tailwind CSS for layout, spacing, typography, and responsive
    behavior.
-   Shared Django base template for consistent navigation and footer.
-   Category cards should have a clear title, short description, and
    clickable affordance.
-   Processing page should explain the selected algorithm and its
    parameters.
-   Upload and parameter controls belong in a single card rather than a
    narrow side panel.
-   Original and processed images should be clearly labeled.
-   Results open in a large standalone dialog: side-by-side comparison on
    wider screens; stacked layout on smaller screens.
-   Show a processing dialog after submission, then the result dialog.
-   Closing the result dialog resets the form so another run can start.
-   Include upload size and accepted format guidance near the upload
    control.
-   Display actionable validation and processing errors.
-   Provide a download action only after successful processing.
-   Use semantic HTML, form labels, keyboard-operable controls, visible
    focus states, and useful image alt text.

## 9. Dependencies

Initial dependency set:

``` text
Django
numpy
opencv-python-headless
Pillow
```

This is a package list, not a pinned lockfile. Verify compatible
versions in the development environment and record tested versions in
`requirements.txt`. Update that file whenever dependencies change.

Use `opencv-python-headless` because the application does not need
OpenCV desktop GUI functionality.

For the MVP, Tailwind CSS is loaded through the Play CDN script in the
base template. A compiled Tailwind CLI build (which may require
Node.js/npm as a development tool) is deferred until after the MVP and
must be documented before production deployment. Do not introduce a
JavaScript framework for the MVP.

## 10. Error handling

Provide user-friendly errors for: - No image uploaded. - Upload exceeds
2 MiB. - Unsupported format. - Invalid or corrupted image. - Image
dimensions exceed configured limits. - Missing required second image for
ORB. - Invalid algorithm parameters. - No detectable faces or no usable
feature descriptors. - Unexpected processing failure.

Do not expose stack traces, local filesystem paths, or internal
exception details in browser responses. Log concise diagnostics
server-side without logging image bytes.

## 11. Testing strategy

At minimum, test: - Homepage and category routes. - Upload size boundary
and oversized upload. - Invalid format, corrupt image, and empty
upload. - Image dimension and pixel-count restrictions. - Parameter
validation for each algorithm. - Algorithm output shape and dtype. - ORB
behavior with missing images and images with no usable descriptors. -
Temporary data cleanup on success and failure. - Processed-image
response content type and download behavior. - Responsive and accessible
core form interactions through appropriate frontend checks.

Use generated test fixtures rather than relying on private user images.

## 12. Explicitly out of scope for MVP

-   User registration, login, profiles, and saved histories.
-   Permanent image storage or galleries.
-   Celery and Redis task queues.
-   Docker and container orchestration.
-   Cloud deployment configuration.
-   React, Vue, or a separate REST API.
-   All algorithms from the original wishlist.
-   Batch processing and video processing.
-   Real-time camera processing.

## 13. Future extension principles

When the MVP is stable, future work may add: - More algorithms under
existing categories. - Celery and Redis for asynchronous workloads. -
Docker for reproducible deployment. - Cloud object storage only if a
later product requirement justifies retaining files. - API endpoints if
a separate frontend is introduced. - Rate limiting and additional abuse
controls before public deployment.

Future infrastructure must preserve the separation between Django
request handling and reusable OpenCV algorithms.
