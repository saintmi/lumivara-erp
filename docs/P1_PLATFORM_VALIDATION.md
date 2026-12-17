# P1 — Platform Compatibility and ERPNext Proof

Last updated: 2026-12-17  
Status: **IN PROGRESS — clean-core install and 1,132 upstream regression tests PASS; Lumivara-owned integration proof is added but pending CI execution; exact pin ratification remains open**  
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
6. Batch and serial behavior is demonstrated, including native expired-batch rejection. Custom quarantine/quality-hold/recalled-stock enforcement is a P3 deliverable, not a P1 prerequisite.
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

The Frappe and ERPNext patch versions are deliberately recorded independently. Do not assume matching patch numbers are required. Run #24 records exact commit SHAs: Frappe `e3c5247fffaa20697c84d6acbda7e3d493c01d21`; ERPNext `316a03a7b660b672b40f23c75c920128a924669e`. Installed versions: Frappe 16.66.0, ERPNext 16.63.0, Python 3.14.10, Node 24.22.3. Exact pair remains a candidate until P1 exit and broader compatibility review.

Tax/localization compatibility is intentionally excluded from the P1 platform gate. EIL is optional source/reference material only and will be evaluated separately; no EIL dependency is accepted.

## 3. Automated installation proof

Workflow: [P1 — ERPNext v16 compatibility proof](../.github/workflows/p1-erpnext-v16.yml)  
Latest completed baseline run: [GitHub Actions run #24 / 49913521653](https://github.com/saintmi/lumivara-erp/actions/runs/49913521653) on commit `5cc2520`. The subsequent Node 24-native action revalidation [run #25 / 49946091341](https://github.com/saintmi/lumivara-erp/actions/runs/49946091341) on commit `4c443c9` also completed successfully: clean Frappe + ERPNext install/migration, P1 smoke assertions, all nine selected ERPNext regression modules and artifact upload passed. The run executed 1,132 tests: Purchase Order (114), Purchase Receipt (246), Batch (38), Serial No (13), Sales Order (153), Delivery Note (165), Purchase Invoice (140), Sales Invoice (177) and Payment Entry (86). The earlier EIL-coupled run 49909609443 remains important diagnostic evidence: EIL made `Branch.branchs_nitku` mandatory and caused an upstream Purchase Invoice regression fixture to fail. The P1 workflow now excludes EIL entirely. P1 remains open because the clean-core test pass is not the same as Lumivara-specific integrated transaction proof or production pin ratification.

The workflow provisions disposable services (MariaDB 11.8 and Redis 7), installs Python 3.14 / Node 24 / Bench, then:

- initializes Frappe at the exact tag;
- fetches ERPNext at the exact tag;
- creates a disposable site;
- installs ERPNext core only;
- runs ERPNext migrations;
- installs the Frappe-declared `freezegun~=1.5.5` test dependency before upstream ERPNext regression modules;
- checks ERPNext app installation, Python import identity and baseline core DocTypes;
- uploads version, installed-app, DocType, smoke-test and regression-log evidence.

Run #24 artifact: `lumivara-p1-evidence-49913521653` (artifact ID 17055013820; SHA-256 `358d863afc5b32427325d395da27ceb4d76ff6c4870a5ee721c4d7964d0318a6`). Run #25 artifact: `lumivara-p1-evidence-49946091341` (artifact ID 17069011315; SHA-256 `822e5a558432319e0d5bc28bebfc9778ad23e1cfed13acfc7c5b2b3479c49551`). Its log confirms all nine modules passed again: 1,132 upstream tests total; Node 24-native action versions completed all steps successfully. The artifact confirms installed apps are exactly `[frappe, erpnext]`, smoke assertions PASS, and baseline DocTypes include Purchase Receipt, Item, Sales Invoice, Payment Entry, Sales Order, Customer, Delivery Note, Purchase Order, Purchase Invoice, Serial No, Batch and Supplier. Exact commit SHAs are recorded above.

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

The workflow runs upstream ERPNext regression modules for Purchase Order, Purchase Receipt, Batch, Serial No, Sales Order, Delivery Note, Purchase Invoice, Sales Invoice and Payment Entry (1,132 tests in run #24). These are regression tests from upstream; they do not replace Lumivara-specific integrated scenario tests or prove accounting correctness for every Indonesian tax case.

### EIL open issue audit

- [EIL #129 — item price in XML does not consider discount](https://github.com/agile-technica/erpnext-indonesia-localization/issues/129) is open. The report says XML item price may use net rate while separately emitting discount, risking inconsistent unit price/discount/DPP representation. P1 must add a focused regression or explicitly leave this as a release blocker for P5 tax validation.
- [EIL #107 — Coretax Importer never finished](https://github.com/agile-technica/erpnext-indonesia-localization/issues/107) is reopened. The original report concerns an older v15 deployment, so it is not proof of a v16 defect; nevertheless the importer test suite and a representative import must be exercised before EIL can be accepted.

The EIL repository's recent CodeQL workflow run on the pinned commit succeeded, but that is static analysis evidence only—not a substitute for the functional tests above.

### EIL test-quality findings from source review

- The current `tests/test_coretax_exporter.py` imports the exporter from the renamed `erpnext_indonesia_localization...` package but several patch decorators still target the legacy `indonesia_taxes_and_charges...` path. Run 49885832488 confirms that these standalone tests fail with `ModuleNotFoundError`; additional assertions fail because their expected query/preview behavior differs from the pinned implementation. These are upstream test-quality findings, not evidence that Lumivara has modified EIL. Keep the diagnostic visible and do not silently describe it as passing.
- The importer tests largely mock the XLSX reader and database updates. They cover helper behavior but do not by themselves prove a full real-file import, large-file completion, idempotency or recovery after worker failure.
- The XML exporter tests currently visible in the pinned source do not demonstrate the discount/unit-price/DPP case reported in issue #129. Require a dedicated regression fixture before accepting EIL tax export for production.


## 6. Lumivara-owned integration proof added

Test source: [scripts/p1/test_lumivara_p1_transactions.py](../scripts/p1/test_lumivara_p1_transactions.py). The CI workflow copies this Lumivara-owned test module into the disposable ERPNext test namespace at runtime, then executes it separately from upstream tests. No upstream ERPNext source is committed or forked.

Five tests are defined: (1) procure-to-pay Purchase Order → Purchase Receipt → Purchase Invoice with source-document links, Stock Ledger quantity and balanced GL assertions; (2) order-to-cash stock issue → Sales Order → Delivery Note → Sales Invoice → Payment Entry, including source-document links, balanced GL and zero invoice outstanding; (3) batch identity preserved from receipt to delivery and expired batch rejected; (4) expiry-based FEFO batch ordering; (5) serial identity preserved from receipt to delivery and warehouse state updated after dispatch.

Latest workflow attempt: [run #36 / 49948774998](https://github.com/saintmi/lumivara-erp/actions/runs/49948774998) is spending excessive time repeating the nine upstream modules already proven in run #25. The workflow is being adjusted so push CI runs the Lumivara-owned five-test integration proof while the full upstream suite remains manually selectable through workflow_dispatch. This preserves the verified run #25 baseline and avoids repeatedly paying the full regression runtime.

## 7. Remaining P1 execution work

| ID | Work | Evidence | Status |
|---|---|---|---|
| P1-01 | Install pinned Frappe + ERPNext core in CI | Workflow run + artifact | PASS — run #24 |
| P1-02 | Verify baseline ERPNext core DocTypes | Smoke artifact | PASS — clean-core run #24 |
| P1-03 | Verify baseline master/transaction DocTypes | Smoke artifact + regression tests | PARTIAL — 12 core DocTypes checked; expand scenario coverage |
| P1-04 | Execute procure-to-pay transaction | Purchase Order / Purchase Receipt / Purchase Invoice / Stock Ledger / GL evidence | PARTIAL — Lumivara-owned PO → PR → PI and receipt/invoice GL harness committed; run #36 execution pending |
| P1-05 | Execute order-to-cash transaction | Sales Order / Delivery Note / Sales Invoice / Payment Entry / Stock Ledger / GL evidence | PARTIAL — Lumivara-owned SO → DN → SI → Payment Entry and GL/outstanding harness committed; run #36 execution pending |
| P1-06 | Verify batch/serial capture and traceability | Automated test output | PARTIAL — batch/serial lineage, expired-batch rejection and FEFO ordering harness committed; run #36 execution pending |
| P1-07 | Establish tax adapter strategy and file-based Coretax scope | ROADMAP ADR + P5 test matrix | Decision established; P5 format is workflow-specific (XML and/or official Excel/converter), manual final Coretax operation |
| P1-08 | Confirm optional tax adapter boundaries and licensing | ADR + source audit | EIL remains optional; no dependency accepted for P1 |
| P1-09 | Ratify or reject exact platform version pins | ADR + green CI + integrated PoC | OPEN: runs #24 and #25 green; final Lumivara PoC evidence (run #36) and version/upgrade review remain |

## 8. Known blockers and honesty rules

- The Lumivara repository initially contained documentation only: no custom Frappe app, no dependency lock, no CI workflow, no install scripts and no test suite.
- No GitHub Actions runs existed before this P1 workflow was added.
- The current workflow is the first automated compatibility harness. Its result is not known until GitHub Actions executes it.
- If the hosted runner cannot install the stack, fix the harness or record the environmental blocker; do not mark P1 passed.
- If a release pair fails, test the nearest compatible patch pair and update this document and ROADMAP before ratifying it.
- Do not mark P1 complete based on a green install alone; transaction, inventory and accounting behavior remain mandatory.

## 9. Source register

- [Frappe v16 installation requirements](https://docs.frappe.io/framework/user/en/installation)
- [Frappe v16.66.0 release](https://github.com/frappe/frappe/releases/tag/v16.66.0)
- [ERPNext v16.63.0 release](https://github.com/frappe/erpnext/releases/tag/v16.63.0)
- [Frappe supported versions](https://frappe.io/support-versions)
- [EIL repository](https://github.com/agile-technica/erpnext-indonesia-localization)
- [EIL pinned commit](https://github.com/agile-technica/erpnext-indonesia-localization/commit/4c5273d14370920f3517fa75780fa497a0787c02)
- [EIL marketplace listing and supported major versions](https://cloud.frappe.io/marketplace/apps/erpnext_indonesia_localization)
- [EIL open issues](https://github.com/agile-technica/erpnext-indonesia-localization/issues)


## 10. Coretax workflow decision and P1 isolation finding (2026-12-17)

Owner-confirmed Coretax operating model: Lumivara generates and validates the exact current official file format prescribed for each workflow. Some workflows may use XML; others may use official Excel templates and/or DJP converters. An authorized user performs final manual import/upload and required portal-side steps. No DJP/Coretax API, automated browser upload, or automatic submission-status claim is in scope. Store schema/template revision/hash, source-document links, export timestamp, actor and validation report for audit. Record any Coretax receipt/reference/status only from evidence provided by the user or an official result file.

Run 49909609443 exposed an EIL side effect: the app adds mandatory Branch field `branchs_nitku`, which caused upstream ERPNext Purchase Invoice test `test_offsetting_entries_for_accounting_dimensions` to fail because its fixture did not populate the Indonesia-specific field. Six preceding ERPNext regression modules passed (729 tests total); Purchase Invoice ran 140 tests with one error. The CI workflow and smoke test have now been changed to test ERPNext core without EIL. This is a deliberate separation of platform P1 from optional tax adapter P5, not a claim that EIL is unusable in every deployment.


## 11. Run #24 evidence review (2026-12-17)

The artifact was downloaded and inspected, not merely inferred from the green badge.

| Evidence item | Observed result |
|---|---|
| Installed apps | frappe, erpnext only — no EIL |
| Frappe version / commit | 16.66.0 / e3c5247fffaa20697c84d6acbda7e3d493c01d21 |
| ERPNext version / commit | 16.63.0 / 316a03a7b660b672b40f23c75c920128a924669e |
| Runtime | Python 3.14.10, Node 24.22.3, Yarn 1.22.22 |
| Smoke assertions | PASS |
| Baseline DocTypes | 12 checked: Purchase Receipt, Item, Sales Invoice, Payment Entry, Sales Order, Customer, Delivery Note, Purchase Order, Purchase Invoice, Serial No, Batch, Supplier |
| Regression modules | 9 modules, 1,132 tests, all PASS |
| Artifact | ID 17055013820; SHA-256 358d863afc5b32427325d395da27ceb4d76ff6c4870a5ee721c4d7964d0318a6 |

### Remaining P1 work — do not overstate the result

1. Add explicit Lumivara-owned disposable-site scenario scripts that create representative procurement and sales documents and assert resulting GL Entry balances, stock ledger/value effects and document links. Upstream regression tests are broad but are not a substitute for this PoC.
2. Add batch/serial end-to-end traceability, native expired-batch rejection and native expiry-based FEFO ordering. Custom quarantine/quality-hold/recalled-stock enforcement and role-controlled overrides are P3 deliverables.
3. Record exact candidate tags/SHAs and compatibility matrix; test migrations on a clean disposable site and assess patch upgrade behavior before pin ratification.
4. Keep P1 green with EIL absent. EIL's optional adapter review remains separate and must never reintroduce its mandatory Branch NITKU behavior into core flows.
5. The previous Node 20 action-runtime warning was addressed by upgrading checkout to v7.0.1, setup-python to v7.1.0, setup-node to v7.2.0 and upload-artifact to v7.0.2; all four action manifests declare node24. Revalidation is P1 run #25 (49946091341), currently in progress at the time of this update.


## 12. CI workflow maintenance

On 2026-12-17, the workflow action dependencies were upgraded after inspecting the official action manifests and confirming their runtime is Node 24:

| Action | Previous | Updated | Runtime evidence |
|---|---|---|---|
| actions/checkout | v4 | v7.0.1 | action.yml: node24 |
| actions/setup-python | v5 | v7.1.0 | action.yml: node24 |
| actions/setup-node | v4 | v7.2.0 | action.yml: node24 |
| actions/upload-artifact | v4 | v7.0.2 | action.yml: node24 |

The update triggered [P1 run #25](https://github.com/saintmi/lumivara-erp/actions/runs/49946091341). At the time of this documentation update, its Frappe bench initialization step was still running; no result is claimed yet.


### 12.1 CI concurrency correction

The workflow previously used a run-specific concurrency group, so every push launched a separate full ERPNext install and regression run. This caused redundant concurrent validation while the P1 harness was being refined. The group now keys on the Git ref, so a newer run on the same ref supersedes an older run. Runs already started under the former group remain separate and may finish independently. The latest workflow revision is run #33; its result is pending.


## 13. Live status check — 2026-12-17 09:24 +08

Observed directly from GitHub Actions run [#36 / 49948774998](https://github.com/saintmi/lumivara-erp/actions/runs/49948774998), job 153955201271:

- Job status: **in_progress**; no conclusion is available yet.
- Completed successfully: job setup, containers, repository checkout, Python 3.14, Node 24, system dependencies, MariaDB/Redis health, Bench CLI, pinned Frappe bench initialization, pinned ERPNext fetch, disposable-site creation and ERPNext installation, P1 smoke assertions, and installation of the ERPNext regression-test dependency.
- Active step: the nine selected upstream ERPNext regression modules.
- Not yet started: Lumivara-owned transaction/traceability tests and evidence artifact upload.
- Therefore, neither the 1,132 upstream regression suite for this run nor the Lumivara-owned integration suite can be called PASS from run #36 at this observation point. Run #25 remains prior clean-core/Node 24 regression evidence only.

The current Lumivara-owned test file contains **five** tests: P2P stock/GL, O2C stock/GL/payment, batch lineage plus expired-batch rejection, FEFO expiry ordering, and serial lineage. The earlier section describing four tests is historical and should not be used as the current count. Run #36 is the first recorded attempt for this five-test harness. Inspect each test result and artifact before P1 exit; fix and rerun any failure. Candidate pins remain unratified pending compatibility/upgrade review.


### P1/P3 boundary clarification — stock eligibility

P1 proves the pinned native ERPNext baseline, including expired-batch rejection and native expiry-based batch ordering where supported. P1 must not be blocked on a Lumivara quarantine/quality-hold/recall feature that has not yet been implemented. Server-side quarantine, recalled-stock exclusion, role-controlled release and override audit are P3 custom distribution/inventory acceptance tests. The current P1 harness tests expired-batch rejection and FEFO ordering; it does not claim to test Lumivara quarantine or recall controls.
