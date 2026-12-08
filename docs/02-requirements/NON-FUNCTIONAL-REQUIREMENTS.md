# Non-Functional Requirements

  -----------------------------------------------------------------------
  ID                      Area                    Requirement
  ----------------------- ----------------------- -----------------------
  NFR-001                 Security                Validate uploads and
                                                  parameters on the
                                                  server; never trust
                                                  client metadata.

  NFR-002                 Security                Do not expose stack
                                                  traces, secrets, or
                                                  server filesystem paths
                                                  to visitors.

  NFR-003                 Security                Use Django's CSRF
                                                  protection for
                                                  state-changing form
                                                  submissions.

  NFR-004                 Privacy                 Do not intentionally
                                                  persist uploaded or
                                                  processed images after
                                                  processing.

  NFR-005                 Privacy                 Use no-store cache
                                                  directives for
                                                  responses containing
                                                  user image data where
                                                  applicable.

  NFR-006                 Reliability             Temporary resources
                                                  must be cleaned up on
                                                  successful and failed
                                                  processing.

  NFR-007                 Reliability             Invalid inputs must
                                                  produce controlled
                                                  errors rather than
                                                  unhandled application
                                                  failures.

  NFR-008                 Maintainability         Keep OpenCV algorithms
                                                  independent from Django
                                                  views and HTTP
                                                  concerns.

  NFR-009                 Maintainability         Update
                                                  `requirements.txt`
                                                  whenever Python
                                                  dependencies change.

  NFR-010                 Usability               Provide clear labels,
                                                  upload constraints,
                                                  processing feedback,
                                                  and actionable errors.

  NFR-011                 Accessibility           Forms and actions must
                                                  be keyboard-operable
                                                  with labels and visible
                                                  focus states.

  NFR-012                 Responsiveness          Core pages and image
                                                  comparison must work on
                                                  narrow and wide
                                                  viewports.

  NFR-013                 Performance             Enforce upload and
                                                  image-dimension limits
                                                  to bound processing
                                                  memory.

  NFR-014                 Performance             Avoid unnecessary disk
                                                  I/O and duplicate image
                                                  copies where practical.

  NFR-015                 Compatibility           Use supported browser
                                                  features and a
                                                  documented Tailwind
                                                  styling approach.

  NFR-016                 Observability           Log concise server-side
                                                  failures without image
                                                  bytes or sensitive
                                                  content.
  -----------------------------------------------------------------------

## Measurable limits

-   Upload size: 2,097,152 bytes maximum per image.
-   Maximum image width, height, and total pixel count: **TBD**. These
    must be set before release.
-   Processing timeout and concurrency limits: **TBD**, based on
    deployment environment.
-   Browser support matrix: **TBD**; at minimum test current stable
    desktop and mobile browsers.

## Operational note

The MVP is not yet specified for high-volume public production. Before
deployment, define rate limiting, request timeouts, worker memory
limits, secure production settings, HTTPS, and infrastructure-level
upload limits.
