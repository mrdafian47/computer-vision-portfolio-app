# Test Plan

## 1. Purpose

Verify that the MVP meets its functional requirements, protects server
resources, returns correct image results, and does not intentionally
retain user images.

## 2. Scope

### In scope

-   Django routes and templates.
-   Upload validation and limits.
-   Algorithm parameter validation.
-   OpenCV algorithm behavior.
-   Result encoding and download.
-   Temporary resource cleanup.
-   Cache headers and CSRF behavior.
-   Responsive/accessibility smoke checks.

### Out of scope

-   Load testing at production scale.
-   Cloud infrastructure and container tests.
-   Celery/Redis integration.
-   Authentication/authorization testing.

## 3. Test levels

1.  **Unit:** Pure OpenCV functions and parameter validators.
2.  **Integration:** Django views/forms invoking algorithm modules.
3.  **System:** Browser-level upload-to-download workflow.
4.  **Manual UX:** Responsive layout, clarity, keyboard navigation.
5.  **Security checks:** File validation, request limits, CSRF, safe
    errors, cache behavior.

## 4. Environment

-   Supported Python 3 version used by the project.
-   Dependencies installed from `requirements.txt`.
-   Django test settings.
-   Generated local test images.
-   Current stable desktop browser and at least one mobile viewport.

Record exact Python, Django, OpenCV, NumPy, and Pillow versions in test
run notes.

## 5. Entry criteria

-   Project installs from documented instructions.
-   Django checks pass.
-   Algorithm modules exist for features under test.
-   Test fixtures are available.
-   Image dimension/pixel limits have been configured.

## 6. Exit criteria

-   All critical tests pass.
-   No known critical upload-validation or cleanup defect remains.
-   All eight MVP algorithms have unit/integration coverage.
-   Download and result display work.
-   Documentation and traceability matrix reflect implementation.
-   Known limitations are recorded.

## 7. Test data and safety

Use generated images and non-sensitive data. Avoid committing uploaded
user images. Tests should use temporary directories or in-memory buffers
and assert cleanup.

## 8. Defect severity

-   **Critical:** Arbitrary file/path handling, persistent image
    exposure, severe resource exhaustion, or application-wide failure.
-   **High:** Core algorithm workflow broken, upload validation bypass,
    or cleanup failure.
-   **Medium:** Incorrect output, unusable error behavior, or major
    layout issue.
-   **Low:** Minor visual or documentation defect.

## 9. Execution and reporting

Run:

``` bash
python manage.py check
python manage.py test
```

Record test date, commit/version, environment, passed/failed cases,
defects, and retest outcome. Use `TEST-CASE.md` and
`REQUIREMENT_TRACEABILITY.md` as the execution checklist.
