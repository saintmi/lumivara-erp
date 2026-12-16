# P1 — Platform Compatibility and ERPNext Proof

Last updated: 2026-12-17  
Status: **IN PROGRESS — pinned stack, installs, migrations, asset build and smoke assertions pass; regression evidence is being corrected and rerun**  
Authority: [ROADMAP.md](../ROADMAP.md), Phase P1

## 1. Purpose and exit criteria

P1 proves that a reproducible, explicitly pinned Frappe/ERPNext stack can be installed, that the Indonesia localization candidate can be installed on it, and that the core platform can expose the baseline DocTypes needed by Lumivara.

P1 is not complete until the GitHub Actions run is green and its artifact is reviewed. A workflow definition or successful dependency download alone is not evidence of a working ERP.

P1 exit requires:

1. A clean disposable installation from pinned source references.
2. Exact framework, ERPNext and EIL commits recorded in CI artifacts.
3. ERPNext and EIL both install and migrate without errors.
4. EIL Python package imports successfully under its real package name.
5. Required EIL Coretax DocTypes exist after installation.
6. Baseline ERPNext master/transaction DocTypes exist.
7. Representative procure-to-pay and order-to-cash transactions are created and submitted with stock and GL effects verified.
8. Batch and serial behavior is demonstrated, including negative tests for invalid stock states.
9. Compatibility, licensing, open risks and all failed tests are recorded.

## 2. Current candidate pin set (not yet ratified)

| Component | Candidate | Source reference | Status |
|---|---|---|---|
| Frappe Framework | v16.66.0 | [release](https://github.com/frappe/frappe/releases/tag/v16.66.0) | Candidate; clean bench init PASS on run 49885832488 |
| ERPNext | v16.63.0 | [release](https://github.com/frappe/erpnext/releases/tag/v16.63.0) | Candidate; site install and smoke PASS; regression suite blocked by missing test dependency on run 49885832488 |
| ERPNext Indonesia Localization | commit `4c5273d14370920f3517fa75780fa497a0787c02` | [exact commit](https://github.com/agile-technica/erpnext-indonesia-localization/commit/4c5273d14370920f3517fa75780fa497a0787c02) | Candidate; install/migrate/build and site-integrated tests PASS; standalone upstream pytest diagnostics show stale tests |
| Python | 3.14 | [Frappe installation requirements](https://docs.frappe.io/framework/user/en/installation) | Required by current v16 docs |
| Node.js | 24 | same | Required by current v16 docs |
| MariaDB | 11.8 | same | Required by current v16 docs |
| Redis | 7 in CI (Frappe minimum documented as 6+) | same | CI service candidate |

The Frappe and ERPNext patch versions are deliberately recorded independently. Do not assume matching patch numbers are required. The exact pair must pass the install and transaction test suite.

The EIL branch head is pinned by commit SHA rather than the moving `develop` branch. Its project metadata declares a broad Frappe range (`>=14,<17`); that metadata alone is not proof of compatibility. The selected commit is from 2026-11-30 and must be checked in CI.

## 3. Automated installation proof

Workflow: [P1 — ERPNext v16 compatibility proof](../.github/workflows/p1-erpnext-v16.yml)  
Latest inspected run: [GitHub Actions run 49908115848](https://github.com/saintmi/lumivara-erp/actions/runs/49908115848) — clean Frappe init, ERPNext site installation, EIL install/migration, asset build and P1 smoke assertions all passed. The run then failed during the full EIL Frappe test discovery, before ERPNext regressions could start. Root cause is a defect in the pinned upstream EIL test harness, not a missing Frappe module: `erpnext_indonesia_localization/tests/test_utils.py` assigns a `MagicMock` to both `sys.modules['frappe']` and `sys.modules['frappe.utils']` at module import time. Full-app discovery imports this test module and poisons the live Frappe import graph; when another test imports ERPNext Data Import, Python reports `No module named 'frappe.utils.xlsxutils'; 'frappe.utils' is not a package`. The module `frappe/utils/xlsxutils.py` is present in the pinned Frappe v16.66.0 source, so do not add a compatibility shim or downgrade Frappe for this error. The standalone EIL pytest diagnostic also reports 14 passed / 14 failed: stale legacy package paths, mocked test assumptions and a stale expectation for the Sales Taxes and Charges DocType rather than Sales Taxes and Charges Template. The workflow now keeps that full upstream suite as a visible non-gating diagnostic and runs the isolated `erpnext_indonesia_localization.tests.test_coretax_after_install` module as the site-integrated gate, avoiding the module-level mock pollution. The previous run also showed that ERPNext regression tests were skipped because the EIL gate failed; `freezegun~=1.5.5` is installed before those tests once the gate passes. Corrected workflow commit: [d4f69f5](https://github.com/saintmi/lumivara-erp/commit/d4f69f5023862e90414962758d82345d03af48f2). Fresh CI rerun and artifact review are required; P1 remains open.

The workflow provisions disposable services (MariaDB 11.8 and Redis 7), installs Python 3.14 / Node 24 / Bench, then:

- initializes Frappe at the exact tag;
- fetches ERPNext at the exact tag;
- fetches EIL at the exact commit SHA;
- creates a disposable site;
- installs ERPNext and EIL;
- runs migrations and builds EIL assets;
- runs the upstream EIL pytest suite as a visible, non-gating diagnostic because the pinned upstream commit contains stale test imports/assertions; the authoritative EIL gate is the isolated site-integrated Frappe test module;
- runs the isolated site-integrated EIL install test module with strict pipeline failure handling; full-app discovery is not used until upstream test isolation is repaired;
- installs the Frappe-declared `freezegun~=1.5.5` test dependency before upstream ERPNext regression modules;
- checks app installation, Python import identity and required Coretax DocTypes;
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

The pinned EIL source tree contains dedicated tests for Coretax reference doctypes, Coretax Importer, Coretax XML Exporter, tax invoice export/import, Sales Invoice and utility/setup behavior. The workflow runs the site-integrated EIL app test suite as the gating check. Its standalone pytest suite is retained as a visible non-gating diagnostic until the upstream stale import paths and assertions are corrected; it must not be represented as passing.

The workflow also runs upstream ERPNext regression modules for Purchase Order, Purchase Receipt, Batch, Serial No, Sales Order, Delivery Note, Purchase Invoice, Sales Invoice and Payment Entry. These are regression tests from upstream; they do not replace Lumivara-specific integrated scenario tests or prove accounting correctness for every Indonesian tax case.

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
| P1-01 | Install pinned Frappe + ERPNext + EIL in CI | Workflow run + artifact | PASS on run 49885832488: Frappe init, ERPNext install, EIL install/migrate/build |
| P1-02 | Verify EIL app import and DocTypes | Smoke artifact | PASS on run 49885832488: smoke assertions and installed DocType checks passed |
| P1-03 | Verify baseline master/transaction DocTypes | Test output | Not implemented |
| P1-04 | Execute procure-to-pay transaction | Purchase Receipt / Purchase Invoice / GL evidence | Not implemented |
| P1-05 | Execute order-to-cash transaction | Sales Order / Delivery Note / Sales Invoice / GL evidence | Not implemented |
| P1-06 | Verify batch/serial capture and traceability | Automated test output | Not implemented |
| P1-07 | Verify EIL Coretax exporter/importer regression cases | Test matrix and results | Partial: site-integrated app test command passed on run 49885832488; standalone upstream pytest diagnostic has stale import paths/assertions; representative real-file and discount/DPP tests still required |
| P1-08 | Review EIL issue history, license and security posture | Source audit notes | Partial — AGPL-3.0 and open issues #129/#107 recorded |
| P1-09 | Ratify or reject exact version pins | ADR + green CI | Blocked: corrected ERPNext regression rerun and P1-03 through P1-08 remain outstanding |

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
