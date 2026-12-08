# Use Cases

## Actors

-   **Visitor:** Uses the public application without an account.
-   **Browser:** Presents forms, previews, results, and downloads.
-   **Django application:** Validates requests and coordinates
    processing.
-   **OpenCV module:** Executes the selected computer-vision operation.

## UC-001: Browse categories

**Precondition:** The application is available.

**Main flow:** 1. Visitor opens the homepage. 2. System displays the
ten category cards. 3. Visitor selects a card. 4. System opens the
relevant algorithm page.

**Alternate flow:** If a route is unknown, Django returns a not-found
response.

**Postcondition:** Visitor can view the selected algorithm information.

## UC-002: Process a single image

**Precondition:** Visitor is on an algorithm page that accepts one
image.

**Main flow:** 1. Visitor selects an image. 2. Browser may show a local
preview. 3. Visitor sets optional parameters. 4. Visitor submits the
form. 5. Server checks size, content, format, dimensions, and
parameters. 6. Server decodes the image and calls the selected OpenCV
function. 7. Server returns the result. 8. Browser displays original and processed
images in a result dialog. 9. Visitor downloads the processed image if
desired.

**Alternate flows:** - Missing file: show a required-upload error. -
File exceeds 2 MiB: reject it. - Invalid/corrupt image: reject it. -
Invalid parameter: show a field-level or page-level error. - Processing
fails: show a generic message and log a safe diagnostic.

**Postcondition:** Result is delivered to the browser; server-side
temporary resources are released.

## UC-003: View histogram

**Precondition:** Visitor is on the grayscale histogram page.

**Main flow:** 1. Visitor uploads one image. 2. Server validates and
decodes it. 3. Histogram module calculates the grayscale intensity
distribution. 4. Server returns a histogram visualization. 5. Browser
displays the original image and histogram.

**Postcondition:** Visitor can inspect the distribution. A downloadable
histogram image may be provided if implemented.

## UC-004: Download processed image

**Precondition:** A successful processed result is available in the
browser.

**Main flow:** 1. Visitor activates the download action. 2. Browser
downloads the processed image with a safe generated filename.

**Postcondition:** The visitor has a local copy.

## UC-005: Match two images using ORB (proposed)

**Status:** Pending owner confirmation of the two-upload workflow.

**Precondition:** Visitor is on the ORB page and the two-image workflow
is approved.

**Main flow:** 1. Visitor uploads a reference image. 2. Visitor uploads
a query image. 3. Server validates both images independently against the
2 MiB limit and image constraints. 4. Server extracts ORB descriptors
and performs matching. 5. Server returns a match visualization. 6.
Browser displays the result and offers download.

**Alternate flows:** Missing image, invalid image, no descriptors, or no
useful matches must produce a controlled response.

## UC-006: Handle invalid upload

**Precondition:** Visitor submits an invalid file.

**Main flow:** 1. Server checks the request. 2. Server detects the
invalid condition. 3. Server rejects processing and returns a useful
error. 4. No permanent file is created.

**Postcondition:** Visitor can correct the input and retry.
