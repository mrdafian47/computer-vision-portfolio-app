# Product Scope

## MVP scope

### Included

-   Django application with a public homepage.
-   Ten clickable computer-vision categories.
-   A processing page for each MVP algorithm.
-   Django Templates, Tailwind CSS, and vanilla JavaScript.
-   Server-side image decoding and OpenCV processing.
-   2 MiB maximum size per uploaded image.
-   Server-side format, content, dimension, and parameter validation.
-   Original/processed image presentation.
-   Processed image download.
-   Temporary or in-memory processing without intentional permanent
    retention.
-   Responsive and accessible core UI.
-   Automated tests and setup documentation.

### MVP algorithms

1.  Basic: Image Resize.
2.  Histogram: Grayscale Histogram.
3.  Noise: Gaussian Noise.
4.  Filter: Gaussian Blur.
5.  Enhancement: CLAHE.
6.  Detection: Haar Cascade Face Detection.
7.  Feature Matching: ORB Feature Matching.
8.  Morphology: Morphological Operations.
9.  Contour: Contour Detection.
10. Transformation: Image Scaling.

## Explicitly excluded

-   Login, registration, password reset, and user profiles.
-   Database-backed image records or processing history.
-   Permanent upload/result storage.
-   Multiple algorithms per category beyond the initial selection.
-   Video, webcam, and real-time streaming.
-   Batch processing.
-   Celery, Redis, Docker, Kubernetes, and cloud-specific deployment.
-   Separate SPA frontend or required REST framework.
-   Social sharing and public result URLs.

## Constraints

-   Each image upload is limited to 2 MiB.
-   The application is server-side Python/OpenCV.
-   Image data should be processed in memory where practical.
-   If temporary files are used, cleanup is mandatory.
-   Image dimensions and algorithm parameters need additional
    server-side bounds.
-   The app should not use OpenCV desktop GUI functions.

## Release boundary

The MVP is a learning/portfolio application. Before exposing it to
untrusted public traffic, review request rate limits, worker/process
memory limits, timeouts, reverse-proxy upload limits, security settings,
and hosting privacy behavior.

## Change control

Any feature outside the included list is a scope change. Record the
reason, expected value, complexity, and impact on tests/documentation
before implementation.
