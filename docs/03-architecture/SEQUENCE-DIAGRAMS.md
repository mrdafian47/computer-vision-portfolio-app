# Sequence Diagrams

## 1. Single-image processing

``` mermaid
sequenceDiagram
    actor Visitor
    participant Browser
    participant Django as Django View
    participant Validator as Validation
    participant CV as OpenCV Module

    Visitor->>Browser: Select image and parameters
    Visitor->>Browser: Submit form
    Browser->>Django: POST multipart/form-data
    Django->>Validator: Validate size, content, dimensions, parameters
    alt Invalid request
        Validator-->>Django: Validation error
        Django-->>Browser: Error response
        Browser-->>Visitor: Display actionable error
    else Valid request
        Validator-->>Django: Decoded image and validated parameters
        Django->>CV: Process image array
        CV-->>Django: Processed array/result
        Django->>Django: Encode output
        Django-->>Browser: Image response / result payload
        Browser-->>Visitor: Display original and processed result
        Visitor->>Browser: Download result
        Browser-->>Visitor: Save processed image
    end
```

## 2. Invalid or oversized upload

``` mermaid
sequenceDiagram
    actor Visitor
    participant Browser
    participant Django
    participant Validator

    Visitor->>Browser: Choose file and submit
    Browser->>Django: Upload request
    Django->>Validator: Check upload
    Validator-->>Django: Reject (size / format / content / dimensions)
    Django-->>Browser: Controlled error response
    Browser-->>Visitor: Explain how to correct input
```

## 3. Temporary resource cleanup

``` mermaid
sequenceDiagram
    participant Django
    participant Temp as Temporary Resource
    participant CV as OpenCV Module

    Django->>Temp: Create temporary resource if needed
    Django->>CV: Process image
    alt Success
        CV-->>Django: Result
        Django->>Django: Encode and prepare response
    else Failure
        CV-->>Django: Raise processing error
        Django->>Django: Prepare controlled error
    end
    Django->>Temp: Cleanup in finally block
```

## 4. ORB image matching (proposed)

``` mermaid
sequenceDiagram
    actor Visitor
    participant Browser
    participant Django
    participant Validator
    participant ORB as ORB Matching Module

    Visitor->>Browser: Select reference and query images
    Browser->>Django: Submit two images
    Django->>Validator: Validate each image
    alt Either image invalid
        Validator-->>Django: Validation error
        Django-->>Browser: Error response
    else Both valid
        Validator-->>Django: Two decoded arrays
        Django->>ORB: Extract and match descriptors
        ORB-->>Django: Match visualization or no-match result
        Django-->>Browser: Return result
        Browser-->>Visitor: Display result and download action
    end
```

The ORB sequence assumes the proposed two-upload workflow. Confirm it
before finalizing the UI and endpoint.
