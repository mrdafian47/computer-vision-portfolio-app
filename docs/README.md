# Documentation

This directory contains the detailed product, requirements,
architecture, API, testing, and project-management documentation for the
Computer Vision Portfolio App.

## Document map

  -----------------------------------------------------------------------
  Directory                           Purpose
  ----------------------------------- -----------------------------------
  `01-product/`                       Product goals, business rules, MVP
                                      boundaries

  `02-requirements/`                  Functional/non-functional
                                      requirements, SRS, use cases

  `03-architecture/`                  System context, architecture,
                                      components, data model, sequences

  `04-api/`                           Proposed HTTP/API contract

  `05-testing/`                       Test strategy, plan, cases,
                                      traceability

  `06-project-management/`            Epics, user stories, technical debt
  -----------------------------------------------------------------------

## Reading order

1.  `01-product/PRD.md`
2.  `01-product/PRODUCT-SCOPE.md` and `BUSINESS-RULES.md`
3.  `02-requirements/SRS.md`
4.  `03-architecture/SYSTEM-CONTEXT.md` and `SYSTEM-ARCHITECTURE.md`
5.  `04-api/API_CONTRACT.md`
6.  `05-testing/TEST-STRATEGY.md` and `TEST-PLAN.md`
7.  `06-project-management/EPICS.md` and `USER-STORIES.md`

## Status and decision policy

These documents describe the agreed MVP and proposed implementation
contracts. Where implementation details have not yet been confirmed,
they are labeled **Proposed** or **TBD** rather than presented as
existing behavior.

In particular, ORB feature matching needs two images for a true
image-to-image comparison. The recommended two-upload workflow is
documented as proposed and must be confirmed before its final UI/API
behavior is implemented.

Update the relevant documents when product decisions, routes, processing
behavior, limits, or architecture change. Keep `AGENTS.md`, root
`DESIGN.md`, and root `README.md` aligned with this documentation.
