# API / HTTP Contract

## Status

This is a proposed HTTP contract for the Django-rendered MVP, not a
statement that routes are already implemented. Prefer normal Django
views and forms; Django REST Framework is not required.

## General conventions

-   Base origin: application origin.
-   Content type for form submission: `multipart/form-data`.
-   CSRF: required for POST requests using Django CSRF protection.
-   Authentication: none.
-   Upload limit: 2 MiB per image.
-   Image bytes are processed server-side and are not intentionally
    persisted.
-   Responses containing user image data should include
    `Cache-Control: no-store`.
-   Exact URL paths may be adjusted to match implementation, but update
    this document and tests together.

## Proposed routes

  -----------------------------------------------------------------------
  Method                  Path                    Purpose
  ----------------------- ----------------------- -----------------------
  GET                     `/`                     Homepage with category
                                                  cards

  GET                     `/category/<slug>/`     Category information
                                                  and feature list

  GET                     `/category/<slug>/<feature-slug>/`
                                                  Feature form, parameters,
                                                  and preview

  POST                    `/category/<slug>/<feature-slug>/process/`
                                                  Validate and process
                                                  image input

  GET                     `/health/`              Optional lightweight
                                                  health endpoint; omit
                                                  if not needed
  -----------------------------------------------------------------------

## Processing request

### Single-image algorithms

`POST /category/<category-slug>/<feature-slug>/process/`

Multipart fields:

  -----------------------------------------------------------------------------
  Field                   Type              Required          Notes
  ----------------------- ----------------- ----------------- -----------------
  `image`                 File              Yes               JPEG or PNG

  algorithm parameters    Scalar fields     Depends           Must be validated
                                                              server-side

  `csrfmiddlewaretoken`   Token             Yes               Django CSRF
  -----------------------------------------------------------------------------

The 2 MiB limit applies to each image independently.

### ORB request

  Field               Type   Required
  ------------------- ------ ----------
  `reference_image`   File   Yes
  `query_image`       File   Yes

Both images are validated independently against the same upload limits.

## Successful response options

Implementation may use either of these response patterns. Choose one
consistently before building the frontend:

### Option A: Direct image response

-   HTTP `200 OK`
-   `Content-Type: image/png` (or the selected output type)
-   `Content-Disposition: inline` for preview, with a separate download
    route/response if needed
-   `Cache-Control: no-store`

### Option B: HTML result page with encoded/blob result

-   HTTP `200 OK`
-   Render result page with original and processed previews.
-   Avoid unnecessarily embedding huge base64 strings in HTML.
-   A dedicated download response may be used.

**Recommended:** use server-rendered HTML for page structure and a clear
image response/download mechanism. Decide the exact response shape
during implementation and test it.

## Error responses

Use Django form errors or controlled HTTP error pages. Suggested status
mapping:

  -----------------------------------------------------------------------
  Status                              Meaning
  ----------------------------------- -----------------------------------
  400                                 Missing or invalid form fields /
                                      invalid parameters

  404                                 Unknown category or algorithm

  413                                 Request or uploaded file exceeds
                                      configured size

  415                                 Unsupported media type or image
                                      format

  422                                 Valid request structure but image
                                      cannot be processed (optional
                                      convention)

  500                                 Unexpected server-side processing
                                      failure
  -----------------------------------------------------------------------

The implementation may use Django's standard form rendering instead of
JSON error bodies.

## Parameter contract

Each algorithm must document: - Parameter name and type. -
Required/optional status. - Default. - Minimum and maximum or allowed
values. - Validation error message. - Output format.

Do not accept arbitrary OpenCV flags or unbounded numeric values from
the client.

## Download behavior

The download response must: - Return the processed output only. - Use a
safe application-generated filename. - Set a correct image content
type. - Avoid exposing the original uploaded filename in a filesystem
path. - Avoid caching private result data.

## Security requirements

-   Validate actual decoded image content.
-   Enforce size and pixel limits server-side.
-   Apply CSRF protection.
-   Never trust user-provided path or filename.
-   Do not return stack traces or internal exception details.
-   Clean temporary resources after response preparation, including
    failure paths.
