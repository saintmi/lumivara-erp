# P1 — Platform Compatibility and ERPNext Proof

Last updated: 2026-12-17  
Status: **IN PROGRESS — clean ERPNext core CI rerun required after isolating EIL from the platform baseline**  
Authority: [ROADMAP.md](../ROADMAP.md), Phase P1

## 1. Purpose and exit criteria

P1 proves that a reproducible, explicitly pinned Frappe/ERPNext core stack can be installed and expose the baseline DocTypes needed by Lumivara. Indonesian tax/localization apps are optional P5 adapters and must not alter or block the core platform baseline.

P1 is not complete until the GitHub Actions run is green and its artifact is reviewed. A workflow definition or successful dependency download alone is not evidence of a working ERP.

P1 exit requires:

1. A clean disposable installation from pinned source references.
2. Exact Frappe and ERPNext commits recorded in CI artifacts.
3. ERPNext installs and migrates without optional localization apps.
4. Baseline ERPNext master/transaction DocTypes exist.
5. Representative procure-to-pay and order-to-cash transactions are created and submitted with stock and GL effects verified.
6. Batch and serial behavior is demonstrated, including negative tests for invalid stock states.
7. Compatibility, open risks and all failed tests are recorded.

## 2. Current candidate pin set (not yet ratified)

| Component | Candidate | Source reference | Status |
|---|---|---|---|
| Frappe Framework | v16.66.0 | [release](https://github.com/frappe/frappe/releases/tag/v16.66.0) | Candidate; clean bench init PASS on run 49885832488 |
| ERPNext | v16.63.0 | [release](https://github.com/frappe/erpnext/releases/tag/v16.63.0) | Candidate; site install and smoke PASS; regression suite blocked by missing test dependency on run 49885832488 |
| Python | 3.14 | [Frappe installation requirements](https://docs.frappe.io/framework/user/en/installation) | Required by current v16 docs |
| Node.js | 24 | same | Required by current v16 docs |
| MariaDB | 11.8 | same | Required by current v16 docs |
| Redis | 7 in CI (Frappe minimum documented as 6+) | same | CI service candidate |

The Frappe and ERPNext patch versions are deliberately recorded independently. Do not assume matching patch numbers are required. The exact pair must pass the install and transaction test suite.

Tax/localization compatibility is intentionally excluded from the P1 platform gate. EIL is optional and will be evaluated separately in P5 only if it provides measurable value without destabilizing ERPNext core.

## 3. Automated installation proof

Workflow: [P1 — ERPNext v16 compatibility proof](../.github/workflows/p1-erpnext-v16.yml)  
Latest inspected completed run: [GitHub Actions run 49909609443](https://github.com/saintmi/lumivara-erp/actions/runs/49909609443) on commit `d4f69f5`. Frappe init, ERPNext install/migration, EIL install/migration/build, smoke assertions and the isolated EIL integration test passed. The first six ERPNext regression modules also passed: Purchase Order (114 tests), Purchase Receipt (246), Batch (38), Serial No (13), Sales Order (153), and Delivery Note (165). Purchase Invoice then failed one of 140 tests because EIL makes `Branch.branchs_nitku` mandatory while the upstream ERPNext test fixture creates a Branch without that localization-only field. This is direct evidence that EIL changes baseline ERPNext behavior and should not be installed in the platform compatibility job. The next CI revision removes EIL from P1 entirely and tests a clean ERPNext core stack. This does not reject the possibility of using selected tax logic later; it keeps tax work in a separate adapter/P5 validation track. P1 remains open.

The workflow provisions disposable services (MariaDB 11.8 and Redis 7), installs Python 3.14 / Node 24 / Bench, then:

- initializes Frappe at the exact tag;
- fetches ERPNext at the exact tag;
- creates a disposable site;
- installs ERPNext core only;
- runs ERPNext migrations;
- installs the Frappe-declared `freezegun~=1.5.5` test dependency before upstream ERPNext regression modules;
- checks ERPNext app installation, Python import identity and baseline core DocTypes;
- uploads version and smoke-test evidence.

No production credentials, production database, tax identity or customer data are used. The disposable admin password is only a CI test secret-like placeholder and must never be reused outside this workflow.

## 4. Preliminary source audit findings

### 4.1 EIL feature coverage claimed by its own project

The EIL README describes:
- Coretax XML export from Sales Invoices;
- importing official VAT output data from DJP Excel into ERPNext;
- Company / Branch NITKU fields;
- Customer tax identity fields;
- Item goods/services classification;
- UOM reference mapping;
- Coretax transaction code and related tax template metadata.

These are project-documented capabilities, not yet validated against Lumivara's actual transaction cases or current DJP acceptance.

### 4.2 EIL risks requiring explicit tests

- EIL declares compatibility across Frappe 14–16; test the pinned v16 pair rather than trusting metadata.
- Public issue history includes reports about XML discount handling and a Coretax importer that did not finish. Their present status and regression coverage must be reviewed before P1 exit.
- The project README describes export and import handoff; it does not prove that Lumivara can submit directly to Coretax or receive live acceptance.
- Tax templates and sample rates in project documentation are setup examples, not tax advice or a current tax configuration. Obtain practitioner validation during P5.
- EIL is AGPL-3.0. Legal review of deployment, modification and distribution obligations is required before product distribution.

## 5. Test coverage selected for the compatibility run

The pinned EIL source tree contains dedicated tests for Coretax reference doctypes, Coretax Importer, Coretax XML Exporter, tax invoice export/import, Sales Invoice and utility/setup behavior. These tests are not part of the P1 platform gate. EIL is optional; any future evaluation belongs in P5 and must use a separate disposable site or dedicated compatibility workflow.

The workflow runs upstream ERPNext regression modules for Purchase Order, Purchase Receipt, Batch, Serial No, Sales Order, Delivery Note, Purchase Invoice, Sales Invoice and Payment Entry. These are regression tests from upstream; they do not replace Lumivara-specific integrated scenario tests or prove accounting correctness for every Indonesian tax case.

### EIL open issue audit

- [EIL #129 — item price in XML does not consider discount](https://github.com/agile-technica/erpnext-indonesia-localization/issues/129) is open. The report says XML item price may use net rate while separately emitting discount, risking inconsistent unit price/discount/DPP representation. P1 must add a focused regression or explicitly leave this as a release blocker for P5 tax validation.
- [EIL #107 — Coretax Importer never finished](https://github.com/agile-technica/erpnext-indonesia-localization/issues/107) is reopened. The original report concerns an older v15 deployment, so it is not proof of a v16 defect; nevertheless the importer test suite and a representative import must be exercised before EIL can be accepted.

The EIL repository's recent CodeQL workflow run on the pinned commit succeeded, but that is static analysis evidence only—not a substitute for the functional tests above.

### EIL test-quality findings from source review

- The current `tests/test_coretax_exporter.py` imports the exporter from the renamed `erpnext_indonesia_localization...` package but several patch decorators still target the legacy `indonesia_taxes_and_charges...` path. Run 49885832488 confirms that these standalone tests fail with `ModuleNotFoundError`; additional assertions fail because their expected query/preview behavior differs from the pinned implementation. These are upstream test-quality findings, not evidence that Lumivara has modified EIL. Keep the diagnostic visible and do not silently describe it as passing.
- The importer tests largely mock the XLSX reader and database updates. They cover helper behavior but do not by themselves prove a full real-file import, large-file completion, idempotency or recovery after worker failure.
- The XML exporter tests currently visible in the pinned source do not demonstrate the discount/unit-price/DPP case reported in issue #129. Require a dedicated regression fixture before accepting EIL tax export for production.


## 6. Remaining P1 execution work

| ID | Work | Evidence | Status |
|---|---|---|---|
| P1-01 | Install pinned Frappe + ERPNext core in CI | Workflow run + artifact | Rerun pending on clean-core workflow |
| P1-02 | Verify baseline ERPNext core DocTypes | Smoke artifact | PASS on run 49909609443 with EIL installed; clean-core rerun pending |
| P1-03 | Verify baseline master/transaction DocTypes | Test output | Not implemented |
| P1-04 | Execute procure-to-pay transaction | Purchase Receipt / Purchase Invoice / GL evidence | Not implemented |
| P1-05 | Execute order-to-cash transaction | Sales Order / Delivery Note / Sales Invoice / GL evidence | Not implemented |
| P1-06 | Verify batch/serial capture and traceability | Automated test output | Not implemented |
| P1-07 | Establish tax adapter strategy and file-based Coretax scope | ROADMAP ADR + P5 test matrix | P1 excluded; P5 will implement official Excel-template export and manual upload handoff |
| P1-08 | Confirm optional tax adapter boundaries and licensing | ADR + source audit | EIL remains optional; no dependency accepted for P1 |
| P1-09 | Ratify or reject exact platform version pins | ADR + green CI | Blocked: clean-core regression rerun and P1-03 through P1-06 remain outstanding |

## 7. Known blockers and honesty rules

- The Lumivara repository initially contained documentation only: no custom Frappe app, no dependency lock, no CI workflow, no install scripts and no test suite.
- No GitHub Actions runs existed before this P1 workflow was added.
- The current workflow is the first automated compatibility harness. Its result is not known until GitHub Actions executes it.
- If the hosted runner cannot install the stack, fix the harness or record the environmental blocker; do not mark P1 passed.
- If a release pair fails, test the nearest compatible patch pair and update this document and ROADMAP before ratifying it.
- Do not mark P1 complete based on a green install alone; transaction, inventory and accounting behavior remain mandatory.

## 8. Source register

- [Frappe v16 installation requirements](https://docs.frappe.io/framework/user/en/installation)
- [Frappe v16.66.0 release](https://github.com/frappe/frappe/releases/tag/v16.66.0)
- [ERPNext v16.63.0 release](https://github.com/frappe/erpnext/releases/tag/v16.63.0)
- [Frappe supported versions](https://frappe.io/support-versions)
- [EIL repository](https://github.com/agile-technica/erpnext-indonesia-localization)
- [EIL pinned commit](https://github.com/agile-technica/erpnext-indonesia-localization/commit/4c5273d14370920f3517fa75780fa497a0787c02)
- [EIL marketplace listing and supported major versions](https://cloud.frappe.io/marketplace/apps/erpnext_indonesia_localization)
- [EIL open issues](https://github.com/agile-technica/erpnext-indonesia-localization/issues)


## 9. Coretax workflow decision and P1 isolation finding (2026-12-17)

Owner-confirmed Coretax operating model: Lumivara generates and validates the current official Excel workbook template; a user reviews and uploads it manually in Coretax. No DJP/Coretax API, automated browser upload, or automatic submission-status claim is in scope. Store template revision/hash, source-document links, export timestamp, actor and validation report for audit. Record any Coretax receipt/reference/status only from evidence provided by the user or an official result file.

Run 49909609443 exposed an EIL side effect: the app adds mandatory Branch field `branchs_nitku`, which caused upstream ERPNext Purchase Invoice test `test_offsetting_entries_for_accounting_dimensions` to fail because its fixture did not populate the Indonesia-specific field. Six preceding ERPNext regression modules passed (729 tests total); Purchase Invoice ran 140 tests with one error. The CI workflow and smoke test have now been changed to test ERPNext core without EIL. This is a deliberate separation of platform P1 from optional tax adapter P5, not a claim that EIL is unusable in every deployment.
