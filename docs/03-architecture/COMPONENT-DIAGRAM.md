# Component Diagram

The following is a logical MVP component view. It describes intended
boundaries, not proof that implementation already exists.

``` mermaid
flowchart TB
    Visitor[Visitor]
    Browser[Browser UI<br/>Django Templates + Tailwind + JS]
    Routes[Django URL Router]
    Views[Web Views / Request Orchestration]
    Validation[Upload and Parameter Validation]
    Algorithms[OpenCV Algorithm Package]
    Basic[Basic]
    Contour[Contour]
    Histogram[Histogram]
    Noise[Noise]
    Filter[Filter]
    Enhancement[Enhancement]
    Detection[Detection]
    Matching[Feature Matching]
    Morphology[Morphology]
    Transformation[Transformation]
    Encoder[Image Encoding / HTTP Response]
    Temp[Temporary Memory or Secure Temp Files]

    Visitor --> Browser
    Browser --> Routes
    Routes --> Views
    Views --> Validation
    Validation --> Views
    Views --> Algorithms
    Algorithms --> Basic
    Algorithms --> Contour
    Algorithms --> Histogram
    Algorithms --> Noise
    Algorithms --> Filter
    Algorithms --> Enhancement
    Algorithms --> Detection
    Algorithms --> Matching
    Algorithms --> Morphology
    Algorithms --> Transformation
    Algorithms --> Encoder
    Encoder --> Browser
    Views -. optional temporary use .-> Temp
```

## Responsibilities

  -----------------------------------------------------------------------
  Component                           Responsibility
  ----------------------------------- -----------------------------------
  Browser UI                          Navigation, upload form, previews,
                                      progress, result display, download

  Django URL router                   Maps requests to views

  Web views                           Coordinate HTTP workflow and select
                                      algorithm

  Validation                          Enforce upload and parameter rules

  OpenCV package                      Perform image processing
                                      independent of Django

  Encoder/response                    Encode output and return correct
                                      content type

  Temporary resources                 Hold data only during processing;
                                      clean up reliably
  -----------------------------------------------------------------------

## Dependency direction

`web` may import `opencv` modules. The `opencv` package must not import
Django views, request objects, or template code.

## Error boundary

Expected user errors should become controlled HTTP responses. Unexpected
failures should be logged safely and presented as generic errors without
stack traces or filesystem paths.
