# Technical Debt Register

This is an initial risk register. Items are not necessarily existing
defects; they are decisions or risks to resolve during implementation.

  ---------------------------------------------------------------------------------------------
  ID             Item              Impact                      Priority       Resolution / exit
                                                                              condition
  -------------- ----------------- --------------------------- -------------- -----------------
  TD-001         Exact image       Memory/resource exhaustion  High           Choose
                 dimension/pixel                                              conservative
                 limits not set                                               limits,
                                                                              configure,
                                                                              document, and
                                                                              test

  TD-002         ORB input         UI/API rework risk          Medium         Confirm two
                 workflow                                                     uploads vs
                 unconfirmed                                                  bundled sample
                                                                              before
                                                                              implementation

  TD-003         Algorithm         Invalid or expensive        High           Define defaults
                 parameter ranges  operations                                 and bounds per
                 not defined                                                  algorithm

  TD-004         Haar Cascade      Licensing/reproducibility   Medium         Select model,
                 model provenance  risk                                       record
                 not selected                                                 source/license,
                                                                              include setup
                                                                              instructions

  TD-005         Tailwind CLI      CDN styling is not          Low for MVP;   Adopt the Tailwind CLI
                 build deferred    production-ready            Medium before  build and document
                 (CDN used for                                 deployment     commands before
                 MVP)                                                         production

  TD-006         Public endpoint   Availability risk when      High before    Add rate limits,
                 abuse controls    deployed publicly           public         timeouts,
                 deferred                                      production     worker/memory
                                                                              limits

  TD-007         No production     Deployment misconfiguration Medium before  Document HTTPS,
                 deployment                                    deployment     secrets, static
                 profile                                                      files, allowed
                                                                              hosts, secure
                                                                              cookies

  TD-008         Synchronous       Long request latency for    Low for MVP    Measure first;
                 processing        expensive images                           consider
                                                                              Celery/Redis only
                                                                              when justified

  TD-009         Browser           UI inconsistencies          Low            Test and document
                 compatibility                                                supported current
                 matrix                                                       browsers
                 unspecified                                                  

  TD-010         API response      Frontend/backend            Medium         Choose direct
                 contract not      integration ambiguity                      image vs
                 implemented yet                                              HTML/result
                                                                              response and lock
                                                                              contract
  ---------------------------------------------------------------------------------------------

## Debt policy

-   Do not introduce infrastructure to solve hypothetical scale problems
    before measuring.
-   Resolve high-priority security/resource items before public
    production exposure.
-   Update this register when items are resolved or new risks are found.
-   Link debt items to issues/commits when a project tracker is
    introduced.
