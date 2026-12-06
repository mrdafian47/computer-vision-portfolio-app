# Test Strategy

## Principles

-   Test algorithm functions independently from Django.
-   Test untrusted input at the HTTP boundary.
-   Use deterministic, generated fixtures.
-   Verify both successful behavior and failure paths.
-   Test privacy/cleanup claims explicitly.
-   Prefer fast automated tests; supplement with targeted browser
    checks.

## Unit testing

For each algorithm, test: - Expected input shape and supported dtype. -
Output shape and dtype. - Parameter boundaries. - Invalid inputs. -
Stable expected behavior using small synthetic images. - No GUI calls
and no Django dependency.

Use deterministic random seeds for noise-related tests.

## Integration testing

Test: - Route-to-view mapping. - Form and upload validation. - Correct
algorithm dispatch. - Output encoding and content type. - Error
conversion and safe messaging. - Cleanup of temporary resources.

Mock expensive or nondeterministic dependencies only where a focused
test requires it; retain at least some real algorithm integration tests.

## System testing

Exercise the complete browser flow: - Navigate from homepage to
algorithm. - Upload valid input. - Submit parameters. - View original
and result. - Download result. - Repeat with invalid/oversized input.

## Security and privacy testing

-   Spoofed file extension and MIME type.
-   Corrupt and empty files.
-   Upload size boundary.
-   Pixel/dimension limit.
-   Malformed and out-of-range parameters.
-   CSRF enforcement.
-   Safe generated filenames.
-   No persistent image storage.
-   Cleanup on success and exception.
-   No-store cache headers.

## Visual and accessibility testing

-   Desktop and mobile layout.
-   Side-by-side comparison becomes stacked when needed.
-   Form labels and error associations.
-   Keyboard navigation and visible focus.
-   Loading state and disabled/repeated submission behavior.
-   Useful alternative text.

## Regression policy

Every fixed defect should gain a regression test when practical. Update
traceability whenever requirements or tests change.
