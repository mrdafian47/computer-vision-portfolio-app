# Requirement Traceability Matrix

This matrix links requirements to planned test coverage. Test IDs are
defined in `TEST-CASE.md`.

  -----------------------------------------------------------------------
  Requirement ID          Requirement summary     Test IDs
  ----------------------- ----------------------- -----------------------
  FR-001                  Homepage category list  TC-001

  FR-002                  Category navigation     TC-002

  FR-003                  Algorithm description   TC-003
                          and inputs              

  FR-004                  Image upload            TC-004

  FR-005                  2 MiB upload limit      TC-005, TC-006

  FR-006                  Actual content/format   TC-007, TC-008
                          validation              

  FR-007                  Empty/corrupt image     TC-009
                          rejection               

  FR-008                  Dimension/pixel limits  TC-010

  FR-009                  Parameter validation    TC-011

  FR-010                  Algorithm invocation    TC-012

  FR-011                  Processed result        TC-013
                          response                

  FR-012                  Original/result         TC-014
                          comparison              

  FR-013                  Download result         TC-015

  FR-014                  Useful errors           TC-016

  FR-015                  No authentication       TC-017
                          required                

  FR-016                  No permanent image      TC-018
                          retention               

  FR-017                  Temporary cleanup       TC-019

  FR-018                  Processing state        TC-020

  FR-019                  Client-side preview     TC-021

  FR-020                  Responsive layout       TC-022

  FR-021                  ORB two-image flow      TC-023, TC-024
                          (pending)               

  FR-022                  Grayscale histogram     TC-025

  FR-023                  No-face/no-descriptor   TC-026, TC-027
                          handling                

  NFR-001                 Server-side validation  TC-005 to TC-011

  NFR-002                 Safe error output       TC-016

  NFR-003                 CSRF protection         TC-028

  NFR-004                 No intentional image    TC-018
                          persistence             

  NFR-005                 No-store response       TC-029
                          headers                 

  NFR-006                 Cleanup on all paths    TC-019

  NFR-007                 Controlled              TC-007 to TC-011,
                          invalid-input behavior  TC-016

  NFR-008                 Algorithm separation    TC-030

  NFR-011                 Accessible controls     TC-031

  NFR-012                 Responsive behavior     TC-022

  NFR-013                 Resource bounds         TC-005, TC-010
  -----------------------------------------------------------------------

## Coverage notes

-   Add test IDs when requirements or tests are expanded.
-   A requirement without a test is not considered verified.
-   ORB tests remain conditional until the input workflow is confirmed.
-   Manual visual checks supplement automated tests for responsive
    layout and accessibility.
