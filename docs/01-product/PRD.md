# Product Requirements Document (PRD)

## 1. Product summary

The Computer Vision Portfolio App is an educational web application that
demonstrates practical image-processing techniques using Python, OpenCV,
and NumPy. Visitors choose a category, upload an image, run an
operation, inspect the result, and download the processed image.

## 2. Problem and opportunity

Learning computer vision often involves running scripts locally and
viewing output through desktop windows. This project makes selected
examples accessible through a browser and presents them as a portfolio
of practical techniques.

## 3. Goals

-   Demonstrate one practical OpenCV technique in each of ten
    categories.
-   Provide a simple and consistent upload/process/compare/download
    workflow.
-   Keep algorithm code reusable and independent from Django.
-   Demonstrate responsible upload validation and temporary image
    handling.
-   Keep the MVP small enough to build and understand.

## 4. Non-goals

-   User accounts, authentication, profiles, or saved histories.
-   Permanent image hosting or user galleries.
-   Video processing or live camera processing.
-   Batch processing.
-   Full implementation of every originally brainstormed algorithm.
-   Separate React/Vue frontend or mandatory REST API.
-   Celery, Redis, Docker, and cloud deployment in the MVP.

## 5. Target users

-   The project owner, learning and demonstrating computer vision.
-   Visitors, recruiters, peers, or learners exploring the portfolio.
-   Users who want to try a basic image-processing operation in a
    browser.

## 6. Core user journey

1.  Open the homepage.
2.  Browse category cards.
3.  Select a category/algorithm.
4.  Read a short explanation and inspect available parameters.
5.  Upload the required image or images.
6.  Submit the processing request.
7.  See original and processed output.
8.  Download the processed image.

## 7. MVP feature list

  -----------------------------------------------------------------------
  Category                First algorithm         Input
  ----------------------- ----------------------- -----------------------
  Basic                   Image Resize            One image and resize
                                                  setting

  Contour                 Contour Detection       One image and contour
                                                  settings

  Histogram               Grayscale Histogram     One image

  Noise                   Gaussian Noise          One image and noise
                                                  setting

  Filter                  Gaussian Blur           One image and blur
                                                  settings

  Enhancement             CLAHE                   One image and CLAHE
                                                  settings

  Detection               Haar Cascade Face       One image
                          Detection               

  Feature Matching        ORB Feature Matching    Two images (reference
                                                  and query)

  Morphology              Morphological           One image and
                          Operations              operation/settings

  Transformation          Image Scaling           One image and scale
                                                  settings
  -----------------------------------------------------------------------

## 8. Product requirements

-   Public access without login.
-   Django Templates, Tailwind CSS, and vanilla JavaScript.
-   Python 3, Django, OpenCV headless, NumPy, and Pillow.
-   Server-side image processing.
-   Maximum upload size of 2 MiB per image.
-   Validate image content, dimensions, and algorithm parameters.
-   Do not permanently retain uploaded or processed images.
-   Display original and processed images.
-   Allow processed image download.
-   Provide clear loading, success, and error states.
-   Support desktop and mobile layouts.

## 9. Success criteria

The MVP is acceptable when: - All ten category pages can be reached
from the homepage. - Each selected algorithm processes valid input and
returns an appropriate output. - Invalid and oversized uploads are
rejected safely. - Parameters are validated on the server. - Results can
be viewed and downloaded. - Temporary image data is cleaned up. -
Automated tests cover critical validation and processing paths. - Setup
instructions work in a clean Python virtual environment.

## 10. Risks and dependencies

-   Haar Cascade requires a valid cascade model file and a documented
    model source/license.
-   ORB may return no descriptors or matches for unsuitable images.
-   Large image dimensions can consume substantial memory even when the
    file is under 2 MiB.
-   Public unauthenticated endpoints can be abused; rate limiting and
    deployment protections may be needed before public production
    exposure.
-   Tailwind is loaded from the Play CDN for the MVP; a compiled CSS
    build is required before production deployment.

## 11. Open decisions

  -----------------------------------------------------------------------
  Decision                            Status
  ----------------------------------- -----------------------------------
  ORB: two uploaded images or one     Resolved: two uploaded images
  image plus bundled sample           (reference + query)

  Maximum image dimensions / pixel    Resolved: 4096x4096 px and
  count                               8,000,000 pixels

  Exact algorithm parameter defaults  TBD per algorithm
  and ranges                          

  Tailwind CLI build (CDN used        Deferred until after MVP
  for MVP)

  Production hosting and rate         Deferred
  limiting                            
  -----------------------------------------------------------------------
