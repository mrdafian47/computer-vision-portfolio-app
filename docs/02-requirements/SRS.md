# Software Requirements Specification (SRS)

## 1. Introduction

### 1.1 Purpose

This SRS defines the functional and quality requirements for the
Computer Vision Portfolio App MVP.

### 1.2 Scope

The system is a public Django website for running selected
image-processing algorithms using Python, OpenCV, and NumPy. It accepts
user images, processes them on the server, presents results, and offers
downloads without intentionally retaining image files.

### 1.3 Definitions

-   **Visitor:** Unauthenticated person using the website.
-   **Input image:** Image uploaded for processing.
-   **Processed result:** Image or visualization produced by an
    algorithm.
-   **Temporary data:** In-memory data or securely managed temporary
    files used during a request.
-   **Algorithm module:** Reusable Python implementation inside
    `opencv/`.

## 2. Overall description

### 2.1 Product perspective

The application consists of a Django project (`core`), a Django web app
(`web`), an independent OpenCV package (`opencv`), and browser-side
templates/static assets.

### 2.2 User classes

The MVP has one user class: public visitor. No account or role system is
required.

### 2.3 Operating environment

-   Python 3.
-   Django.
-   OpenCV headless, NumPy, Pillow.
-   SQLite for local development.
-   Browser with HTML, CSS, and JavaScript support.
-   Tailwind CSS (Play CDN for the MVP; compiled assets later).

### 2.4 Constraints

-   Maximum 2 MiB per uploaded image.
-   Server-side processing.
-   No permanent image retention.
-   One initial algorithm per category.
-   No Celery, Redis, Docker, or cloud-specific setup in MVP.

## 3. Functional requirements

See `FUNCTIONAL-REQUIREMENTS.md` for FR-001 through FR-023.

## 4. External interface requirements

### 4.1 User interface

-   Homepage with category cards.
-   Algorithm page with description, upload controls, and parameters.
-   Result area with original and processed output.
-   Download action.
-   Loading and error feedback.

### 4.2 Software interfaces

-   Django request/response and template framework.
-   OpenCV and NumPy functions.
-   Pillow for image validation/handling where appropriate.
-   Browser Blob/object URL APIs where useful for previews/downloads.

### 4.3 Communications

The browser communicates with Django over HTTP. Production deployment
must use HTTPS.

## 5. Data requirements

The MVP does not require a database model for uploaded images or
processing history. SQLite is used for Django's normal application
needs. Do not create persistent image records unless the product scope
changes.

## 6. Non-functional requirements

See `NON-FUNCTIONAL-REQUIREMENTS.md` for security, privacy, reliability,
maintainability, accessibility, and performance requirements.

## 7. Processing requirements

Each algorithm must: - Have a documented input contract. - Validate or
clearly specify expected array shape and color channel order. - Have
explicit parameters and safe bounds. - Return a documented result
type. - Avoid GUI calls and Django imports. - Have unit tests using
generated fixtures.

## 8. Error conditions

The system must handle missing uploads, oversized uploads, unsupported
formats, invalid image data, excessive dimensions, invalid parameters,
missing ORB input, no detected faces, absent descriptors, and unexpected
processing errors.

## 9. Acceptance criteria

The MVP is accepted when: 1. Visitors can navigate to all ten
categories. 2. The selected algorithm runs for valid input. 3. Invalid
input is rejected safely. 4. The original and processed results are
presented. 5. Processed output can be downloaded. 6. Image data is not
intentionally retained after processing. 7. Temporary resources are
cleaned up on every path. 8. Tests cover critical functional and
non-functional requirements.

## 10. Open issues

-   Confirm the ORB two-upload workflow.
-   Set maximum width, height, and pixel count.
-   Define parameter defaults and bounds for each algorithm.
-   Select and document the Haar cascade model source and license.
-   Define deployment-specific rate limits and processing timeouts.
