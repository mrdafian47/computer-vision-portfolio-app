# Business Rules

## Purpose

Define user-facing and processing rules for the Computer Vision
Portfolio App MVP.

## Rules

  -----------------------------------------------------------------------
  ID                                  Rule
  ----------------------------------- -----------------------------------
  BR-001                              The application is publicly
                                      accessible and does not require
                                      registration or login.

  BR-002                              Each uploaded image must be no
                                      larger than 2 MiB (2,097,152
                                      bytes). Enforce this on the server.

  BR-003                              The server must validate decoded
                                      image content, not trust only
                                      filename extensions or browser MIME
                                      types.

  BR-004                              Only supported image formats may be
                                      processed. Initial intended formats
                                      are JPEG, PNG, and WebP, subject to
                                      decoder/output support.

  BR-005                              Empty, malformed, corrupted, or
                                      unsupported images must be rejected
                                      with a useful error.

  BR-006                              Image dimensions and total pixel
                                      count must be bounded by
                                      configurable server-side limits.
                                      Exact limits are TBD and must be
                                      documented before release.

  BR-007                              All algorithm parameters must be
                                      validated server-side.

  BR-008                              Uploaded and processed images must
                                      not be retained permanently by the
                                      application.

  BR-009                              Prefer in-memory processing. If
                                      temporary disk files are necessary,
                                      they must be securely created and
                                      deleted on success and failure.

  BR-010                              A successful operation must provide
                                      the processed result to the browser
                                      and support downloading it.

  BR-011                              Where the operation accepts one
                                      image, show the original and
                                      processed image.

  BR-012                              Feature matching compares two
                                      images. The proposed workflow is
                                      reference image plus query image;
                                      final interaction remains subject
                                      to owner confirmation.

  BR-013                              No user image history, gallery, or
                                      account-based persistence is
                                      included in the MVP.

  BR-014                              User-facing errors must not expose
                                      stack traces, internal paths, or
                                      secrets.

  BR-015                              Responses containing user image
                                      data should use appropriate
                                      no-store cache directives.
  -----------------------------------------------------------------------

## Algorithm rules

-   Basic: image resize.
-   Contour: contour detection.
-   Histogram: grayscale histogram.
-   Noise: Gaussian noise.
-   Filter: Gaussian blur.
-   Enhancement: CLAHE.
-   Detection: Haar Cascade face detection.
-   Feature Matching: ORB feature matching.
-   Morphology: morphological operations.
-   Transformation: image scaling.

The MVP implements one representative algorithm per category. Further
algorithms require scope approval.

## Privacy wording

The application sends images to the server for Python/OpenCV processing.
It does not intentionally retain them after the request. Do not claim
that images never reach server infrastructure: request data can exist
transiently in application memory, temporary storage, reverse proxies,
or hosting infrastructure.

## Rule changes

Changes to upload limits, supported formats, persistence,
authentication, or algorithm behavior require corresponding updates to
the PRD, SRS, API contract, tests, and traceability matrix.
