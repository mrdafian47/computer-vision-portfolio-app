# System Context

## Context

The application is a public website. A visitor interacts through a
browser. The Django server receives image uploads, validates them,
invokes local OpenCV/NumPy code, and returns the result.

``` mermaid
flowchart LR
    Visitor[Visitor]
    Browser[Web Browser]
    App[Computer Vision Portfolio App<br/>Django + OpenCV + NumPy]
    Static[Static assets<br/>CSS / JavaScript]
    Model[Haar Cascade model file]

    Visitor <--> Browser
    Browser <-->|HTTP / HTTPS| App
    Browser --> Static
    App --> Model
```

## External actors and dependencies

  -----------------------------------------------------------------------
  Actor/dependency                    Interaction
  ----------------------------------- -----------------------------------
  Visitor                             Browses categories, uploads images,
                                      downloads output

  Browser                             Renders templates, sends forms,
                                      displays image results

  Django                              Handles HTTP, validation, routing,
                                      and response generation

  OpenCV/NumPy                        Performs local image-processing
                                      operations

  Pillow                              Optional image validation/format
                                      support

  Haar Cascade model                  Local classifier data required for
                                      face detection
  -----------------------------------------------------------------------

## Trust boundaries

-   Browser input is untrusted.
-   Uploaded file metadata is untrusted.
-   Algorithm parameters are untrusted until validated.
-   The server is responsible for validation and resource limits.
-   Model files and application code are trusted deployment assets and
    must be verified.

## Network and privacy

Image bytes are sent from the visitor's browser to the application
server. The application should not intentionally retain those bytes
after processing. Use HTTPS in production and review
reverse-proxy/hosting request-body handling before making privacy
claims.

## Out of scope

No external AI inference service, account provider, cloud object
storage, or background task service is required for the MVP.
