Test Plan — Storefront Web Application
1. Objective

    The objective of this testing is to verify that the storefront application (product browsing, cart, discount codes, checkout, and order confirmation) behaves according to the specified requirements, and to identify functional, calculation, and validation defects before the application would be considered release-ready.

    Specifically, this plan aims to:

    * Validate that cart, pricing, discount, tax, and total calculations are accurate to the specification.
    * Validate that stock and quantity constraints are enforced correctly.
    * Validate that checkout form validation prevents invalid orders.
    * Validate that the confirmation page accurately reflects what the shopper ordered and paid.
    * Identify and document defects with enough detail for a developer to reproduce and fix them.
    * Provide a foundation of automated Playwright tests that can be re-run as a regression suite.

2. Scope

    feature need to be tested:
        Product listing: name, price, stock level display
        Add-to-cart behaviour, including stock limits and out-of-stock handling
        Cart: quantity changes, minimum quantity of 1, item removal
        Cart indicator/badge in navigation
        Subtotal calculation
        Discount code application (SAVE10, case-insensitivity, whitespace trimming, no stacking)
        Tax calculation (8% on post-discount subtotal)
        Shipping (flat 5.00)
        Total calculation
        Currency/number formatting (two decimal places everywhere)
        Checkout form validation (name, email)
        Gift message (optional field, shown verbatim on confirmation)
        Order confirmation page (item count, total paid)

3. Test Methodology
    Exploratory testing, Functional testing, Integration testing , Smoke tetsting, sanity testing, Regression testing ,System testing

4. Test Approach
    Writing test scenarios and test cases.

5. Assumption
    * The app is run locally via a static file server, per its README, with no build step..
    * The app is a single-page or lightly multi-page storefront with no backend persistence beyond the * * * * current browser session (nothing suggests otherwise).
    *  Only one browser/session is tested at a time — no multi-user or concurrency scenarios apply.
    * Discount code SAVE10 is the only code defined; testing does not assume other codes exist.
    * Testing targets a single modern desktop browser (e.g. Chromium via Playwright) as the primary target, with a quick cross-browser sanity pass in Firefox/WebKit if time allows.
    * "Validly formatted email" is interpreted using standard, common-sense email format rules (e.g. name@domain.tld), since the spec doesn't give an exact regex.

6. Risks
    When assumptoin fails, we will be in risk to overcome it, we have backup plans.

7. Back-up plan
    * If the app fails to run at all, fall back to a static code review of the source to at least identify likely defects and note the blocker clearly in the bug report.
    * If time runs short, the smoke and sanity suites are protected first — they give the best signal-per-minute — and deeper regression/edge cases are trimmed or explicitly marked as "not covered, due to time."
    * If a specific Playwright test proves too flaky to stabilise in the time available, it's marked as test.fixme() with a comment explaining why, rather than left silently broken or deleted without a trace.
    * Manual test case documentation exists independently of the automation, so even if automation for a given area doesn't land, the coverage and findings for that area are still captured and reported.

8. Roles and Responsibilities
    Test Engineer:
        * Understand the customer requirements.
        * Write the test scenarios and test cases.
        * Test engineers should participate in brainstorming meetings.
        * Test engineers should perform optimized testing.
        * Test engineers should review the test cases and execute them.
        * Test engineers should perform Functional Testing, Integration Testing, and System Testing.
        * Log defects in the defect tracking tool.
        * Test engineers should provide KT to other test engineers.

    Automation Engineer:
        * Writes and maintains the Playwright suite.

9. Scheduling
    We mention start date and end date for each testing activities.

10. Defect Tracking
    Here after finding the defect in the software we neet to loging to defect traking tool and search for duplicate defects if not duplicate defect then prepare the defect report.

11. Environment
    * Laptop - HP
    * Browser: Chromium using Playwright. Firefox and WebKit can be used for basic cross-browser testing if time permits.
    * Automation Tool: Playwright (Python).
    * Operating System: Any OS supported by Playwright (Windows, macOS, or Linux).
    * Environment: Local environment only. No staging or production environment is available.


12. Test Automation
    Tool: Playwright, using Python for type safety and clearer test data structures.

13. Deliverables
    GitHub repository containing the app (optional but included for reproducibility), the Playwright test suite, the test plan, the test cases, and the bug report.
    README.md — install and run instructions for the Playwright suite.
    test-plan.md — this document.
    test-cases.md (or spreadsheet) — the detailed smoke/sanity/regression test cases.
    bug-report.md — the list of defects found, with repro steps and severity/priority.
    A short note on AI-assisted tooling — where it helped, and where its output had to be corrected or overridden.





