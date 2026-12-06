# User Stories

## Epic: Discovery and navigation

### US-001: Browse CV categories

As a visitor, I want to see the available computer-vision categories so
that I can explore the portfolio.

**Acceptance criteria** - Homepage displays all eight MVP categories. -
Each card has a clear title and short description. - Cards are keyboard
accessible and navigate to the correct page.

### US-002: Read algorithm information

As a visitor, I want to understand what an algorithm does and what input
it needs before uploading an image.

**Acceptance criteria** - Page describes the algorithm in
beginner-friendly language. - Required inputs and adjustable parameters
are shown.

## Epic: Image processing

### US-003: Upload an image

As a visitor, I want to upload an image so that I can try an algorithm.

**Acceptance criteria** - Supported formats are explained. - Server
rejects files larger than 2 MiB. - Server validates actual image content
and configured dimensions.

### US-004: Configure an operation

As a visitor, I want to adjust supported parameters so that I can
explore how they affect the output.

**Acceptance criteria** - Controls have labels and defaults. - Invalid
or out-of-range values are rejected server-side.

### US-005: View processing output

As a visitor, I want to compare the original and processed image so that
I can understand the effect.

**Acceptance criteria** - Original and result are clearly labeled. -
Layout adapts to narrow screens. - Errors do not leave a misleading
stale result.

### US-006: Download output

As a visitor, I want to download the processed image so that I can use
it locally.

**Acceptance criteria** - Download is available after successful
processing. - Filename is generated safely. - Download contains the
processed output.

## Epic: Privacy and reliability

### US-007: Use the site without an account

As a visitor, I want to try the tools without registering.

**Acceptance criteria** - No login is required for the MVP flow.

### US-008: Have images handled temporarily

As a visitor, I want the application not to retain my images so that I
can use the tool with greater privacy.

**Acceptance criteria** - Application does not intentionally persist
uploaded or processed images. - Temporary files are cleaned up on
success and failure. - Privacy wording accurately explains server-side
processing.

### US-009: Receive understandable errors

As a visitor, I want clear feedback when an upload or operation fails so
that I can correct it.

**Acceptance criteria** - Missing, oversized, unsupported, corrupt, and
invalid-parameter cases have useful messages. - Internal stack traces
and paths are not exposed.

## Epic: Computer vision learning

### US-010: Explore each category

As a learner, I want at least one working algorithm in each category so
that I can explore a range of computer-vision techniques.

**Acceptance criteria** - One algorithm is available for each of the
eight categories. - Each algorithm has tests and a short explanation.

### US-011: Compare two images with ORB (proposed)

As a learner, I want to compare features between two images so that I
can observe keypoint matching.

**Acceptance criteria** - Requires reference and query images if the
two-upload workflow is confirmed. - Handles missing descriptors and
no-match cases. - Displays a match visualization and provides a
download.

**Status:** Pending confirmation of the two-image workflow.
