# Epics

## EPIC-01: Project foundation

**Goal:** Establish a reproducible Django/Python project.

Stories: - Create and document virtual environment setup. - Initialize
Django project and `web` app. - Create independent `opencv` package. -
Configure static assets and Tailwind styling (CDN for the MVP). -
Establish dependency management and `.gitignore`.

Acceptance: A clean environment can install dependencies, run Django
checks/migrations, and start the site.

## EPIC-02: Portfolio navigation and UI

**Goal:** Let visitors discover the ten CV categories.

Stories: - Build shared base template. - Build homepage category
cards. - Build category/algorithm page. - Add responsive layout and
accessible navigation.

Acceptance: All categories are reachable and usable on desktop/mobile.

## EPIC-03: Secure image input

**Goal:** Accept valid images safely.

Stories: - Add upload form. - Enforce 2 MiB limit. - Validate image
bytes and formats. - Enforce dimensions/pixel limits. - Validate
algorithm parameters. - Add clear error messages.

Acceptance: Invalid input is rejected server-side without processing.

## EPIC-04: Core algorithm integration

**Goal:** Implement one algorithm in each category.

Stories: - Implement resize. - Implement contour detection. - Implement
grayscale histogram. - Implement Gaussian noise. - Implement Gaussian
blur. - Implement CLAHE. - Implement Haar Cascade detection. - Implement
ORB matching after workflow confirmation. - Implement morphology. -
Implement image scaling.

Acceptance: Each algorithm has documented inputs, validated parameters,
output behavior, and tests.

## EPIC-05: Result presentation and download

**Goal:** Show and export results.

Stories: - Return processed image/visualization. - Display original and
result. - Add safe download filename and response. - Add loading and
success states.

Acceptance: Visitor can inspect and download the result.

## EPIC-06: Privacy, cleanup, and hardening

**Goal:** Avoid image retention and handle failures safely.

Stories: - Prefer in-memory processing. - Add temporary-file cleanup if
required. - Add no-store headers. - Ensure cleanup on exception. - Avoid
sensitive logging. - Review CSRF, request limits, and resource
constraints.

Acceptance: No image artifacts remain in application-managed persistent
storage after processing.

## EPIC-07: Testing and documentation

**Goal:** Make the MVP verifiable and maintainable.

Stories: - Add unit and integration tests. - Complete test plan and
traceability. - Update README and architecture docs. - Verify clean
setup from scratch.

Acceptance: Tests pass and documentation matches the implementation.
