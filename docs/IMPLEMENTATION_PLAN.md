# Lumivara ERP — Implementation Plan

Last updated: 2026-12-17  
Status: **Execution plan — phase order and acceptance gates are governed by ROADMAP.md**  
Authority: [ROADMAP.md](../ROADMAP.md)  
Related: [ARCHITECTURE.md](ARCHITECTURE.md) · [ERPNext_FIT_GAP.md](ERPNext_FIT_GAP.md) · [P1_PLATFORM_VALIDATION.md](P1_PLATFORM_VALIDATION.md) · [FINANCE_ACCOUNTING_FIT_GAP.md](FINANCE_ACCOUNTING_FIT_GAP.md) · [INDONESIA_TAX_FILE_WORKFLOW.md](INDONESIA_TAX_FILE_WORKFLOW.md)

## 1. Execution rules

1. Follow the authoritative phase sequence P0–P7 in ROADMAP.md. This document decomposes work; it cannot change scope or phase gates.
2. Keep ERPNext as the operational ERP and Odoo as the sole accounting/tax ledger. No parallel GL/AR/AP; implement the ERPNext↔Odoo integration only after the posting boundary is proven.
3. Implement Lumivara behavior in a separately versioned Lumivara Frappe app. Keep upstream Frappe/ERPNext close to upstream.
4. EIL is optional audit/reference material, never a platform dependency. Reuse only after source/license/security/behavior review.
5. Coretax exchange is file-based and workflow-specific (XML, official Excel/converter or other documented format); no DJP API or automated browser upload.
6. No production deployment, production migration, destructive data action or tax/accounting compliance claim without explicit evidence and owner authorization.
7. Every task must identify source requirement, phase, code/document owner, test evidence, operational limitation and rollback/upgrade impact.
8. Work in reviewable commits on the agreed main-branch policy; avoid unnecessary branches and duplicate docs.

## 2. Roles and permission baseline

| Role | Primary responsibilities | Key restrictions |
|---|---|---|
| System Administrator | Platform configuration, users, integrations, backups and technical operations | No silent alteration of submitted financial/tax evidence |
| Sales | Customer, quotation, sales order, delivery coordination | Cannot override credit/qualification blocks without approval |
| Sales Manager | Pricing/discount/credit exceptions and sales approvals | Overrides require reason and audit event |
| Purchasing | Supplier, RFQ, PO and supplier coordination | Cannot approve own high-risk purchase exceptions |
| Warehouse / Stock Keeper | Receiving, batch/serial capture, picking, transfer, stock opname | Cannot release own quarantine hold without assigned authority |
| Quality / Compliance | Inspection, quarantine/release, recall evidence, licence/permit monitoring | Cannot erase hold/recall history |
| Service Technician | Installation, maintenance, calibration and service records | Cannot alter financial postings or tax outcomes |
| Service Manager | Service approval, SLA, warranty and service-cost review | Controlled access to service contract values |
| Accountant | Sales/purchase accounting documents, payments, journals and reconciliation | No tax rule publication or period close without designated approval |
| Finance Manager | COA/policy, close, bank and financial statement review | Reopening closed periods requires approval and audit |
| Tax Officer | Tax profiles, tax classification review, tax file preparation and result recording | Cannot claim submission/acceptance without Coretax evidence |
| Tax/Finance Approver | Approve tax rules, exceptions, period close and export handoff | Separation of duties for preparation vs approval where feasible |
| Executive | Read-only dashboards, profitability, cash and risk indicators | No direct mutation of source records by dashboard action |

Permission implementation must be tested by role, company, branch, warehouse, document owner and workflow state. The matrix is a baseline and must be refined during P2/P3/P4.

## 3. Work package plan

### P0 — Governance and repository baseline

| ID | Deliverable | Acceptance evidence |
|---|---|---|
| P0-01 | Master roadmap and supporting-document register | Links resolve; phase/status terminology consistent |
| P0-02 | Architecture decisions ADR-000 through ADR-007 | Owner decision and rationale recorded |
| P0-03 | License/dependency register | Exact licenses, versions, provenance and obligations documented |
| P0-04 | Secret/data handling policy | CI fixtures synthetic; no production identifiers/secrets in Git |
| P0-05 | Repository governance | Main branch protection/review policy documented and verified |

### P1 — Platform compatibility and ERPNext proof

| ID | Deliverable | Acceptance evidence |
|---|---|---|
| P1-01 | Clean pinned Frappe/ERPNext disposable bench | CI install/migration PASS; exact tags and SHAs in artifact |
| P1-02 | Baseline DocType and app smoke assertions | Required core DocTypes and installed-app list verified; EIL absent |
| P1-03 | Procure-to-pay transaction PoC | Create PO → Purchase Receipt → Purchase Invoice; assert stock and GL effects |
| P1-04 | Order-to-cash transaction PoC | Create SO → Delivery Note → Sales Invoice → Payment Entry; assert stock, AR, revenue, tax-account and GL effects |
| P1-05 | Batch/serial traceability PoC | Receipt-to-delivery lineage and forward/backward traceability evidence |
| P1-06 | Native invalid-stock negative test | Expired-batch rejection and native expiry ordering are proven on the pinned ERPNext baseline. Custom quarantine/quality-hold/recalled-stock enforcement and authorized overrides are P3 deliverables, tested after the Lumivara app implements them |
| P1-07 | Version/upgrade compatibility matrix | Exact Frappe/ERPNext/Python/Node/MariaDB/Redis pair and migration behavior recorded |
| P1-08 | Optional EIL audit | Source/fixtures/hooks/DocTypes/license/permissions/tests reviewed separately; no core CI coupling |
| P1-09 | P1 exit report | All pass/fail/open items listed; candidate pins ratified or rejected by ADR |

Current P1 technical evidence (2026-12-17): run #25 passed 1,132/1,132 upstream regression tests across nine modules; run #38 passed clean install, smoke assertions and all five Lumivara-owned P2P/O2C, stock/GL, batch/expiry/FEFO and serial traceability tests. See the authoritative [P1 exit record in ROADMAP.md](../ROADMAP.md). These tests establish the pinned CI baseline, not the ERPNext↔Odoo posting boundary or P4/P5 accounting and tax acceptance.

### P2 — UX discovery and frontend prototype

| ID | Deliverable | Acceptance evidence |
|---|---|---|
| P2-01 | Actor/task journey inventory | Sales, purchasing, warehouse, finance, tax, service and executive journeys mapped |
| P2-02 | Supplier/PBF benchmark evidence | Legitimate PBF/PBAK trial or owner-provided recordings; unknowns marked |
| P2-03 | Navigation and workspace map | Role-based menu, search, dashboard and action entry points |
| P2-04 | Design system | Lumivara tokens, typography, status semantics, responsive and accessibility rules |
| P2-05 | Six workflow prototypes | Initial synthetic clickable prototype committed; static validator passed in P2 CI run #1 (`49950676900`); Chromium interaction run #11 (`49952388127`) passed; owner task validation remains pending |
| P2-06 | Task-based usability evaluation | Completion time, first-pass errors, accessibility and friction documented; not yet run |
| P2-07 | ADR-001 frontend ratification | Desk-first hybrid accepted or changed based on prototype evidence |

### P3 — Core distribution and inventory

| ID | Deliverable | Acceptance evidence |
|---|---|---|
| P3-00 | Provision dedicated Lumivara app repository | **PASS (2026-12-17):** private `saintmi/lumivara`, default branch `main`; connected integration push/admin permissions verified. [Issue #1 closed](https://github.com/saintmi/lumivara-erp/issues/1). |
| P3-00a | Bootstrap Frappe app package | **PASS:** main CI #29 passed static checks, clean Frappe/ERPNext site creation, ERPNext install, Lumivara install, migration, app tests and installed-app boundary on pinned Frappe v16.66.0 / ERPNext v16.63.0. [CI evidence](https://github.com/saintmi/lumivara/actions/runs/50021343813); [Issue #4 closed](https://github.com/saintmi/lumivara-erp/issues/4). |
| P3-01 | Shared master data | **IN PROGRESS:** draft [PR #1](https://github.com/saintmi/lumivara/pull/1) implements source-scoped external identifiers mapped only to existing Company, Customer, Item, Supplier, UOM or Warehouse records; exact case-sensitive SHA-256 identity key; server-side duplicate/reference validation; DB unique index; System Manager-only permissions. Actual PR-head clean-site CI pending. Broader master data, role/branch scopes and admin UAT remain open. |
| P3-02 | Procure-to-pay operational workflow | MR/RFQ/PO/receipt/inspection/hold-release/supplier invoice |
| P3-03 | Order-to-cash operational workflow | Qualification/credit/quotation/SO/allocation/delivery/invoice/return |
| P3-04 | Batch and serial capture | Receipt and every stock movement preserve batch/serial provenance |
| P3-05 | FEFO allocator | Earliest eligible expiry allocation; explainable override and negative tests |
| P3-06 | Quarantine, expiry and recall | Hold/release, damage/disposal, forward/backward recall and acknowledgement |
| P3-07 | Multi-warehouse and barcode | Transfers, opname, UOM, barcode and label workflows |
| P3-08 | Operational audit/permissions | Role, branch, warehouse and approval test matrix |

### P4 — Finance and accounting

| ID | Deliverable | Acceptance evidence |
|---|---|---|
| P4-00 | ERPNext↔Odoo posting boundary proof ([spec](P4_ERPNext_ODOO_POSTING_BOUNDARY.md)) | Tested no-duplicate-GL operational configuration, 24 integration scenarios, idempotent event contract and reconciled stock valuation/GRNI/COGS/AR/AP/tax |
| P4-01 | Indonesian COA and accounting policy | Finance owner/practitioner-reviewed mapping |
| P4-02 | Native ERPNext accounting fit-gap | Native/config/custom decisions; no duplicate GL |
| P4-03 | AR/AP and payment workflows | Aging, allocation, advance, collection and payable scenarios |
| P4-04 | Bank reconciliation | Import, match, duplicate, reversal and exception scenarios |
| P4-05 | Stock valuation and landed cost | Receipt/invoice/landed-cost/stock-to-GL reconciliation |
| P4-06 | Assets and depreciation | Acquisition, capitalization, depreciation, impairment and disposal |
| P4-07 | Dimensions and branch reporting | Company/branch/cost center/project balances and drill-down |
| P4-08 | Period close | Accruals, stock, bank, AR/AP, tax-to-GL and approval checklist |
| P4-09 | Golden accounting test pack | ACC-001–ACC-020 in FINANCE_ACCOUNTING_FIT_GAP.md pass |

### P5 — Indonesian tax and regulatory evidence

| ID | Deliverable | Acceptance evidence |
|---|---|---|
| P5-00 | Odoo edition/version/module/license verification | Clean candidate install; exact addon manifest/source and license inventory; required GL, AR/AP, bank, reports and tax workflows proven |
| P5-01 | Official workflow/format registry | Each tax workflow has source, retrieval date, format, version, hash and manual steps |
| P5-02 | Tax identity profile | Company/branch/customer identity fields; no unrelated core DocType mandatory regressions |
| P5-03 | Tax rules and calculation snapshots | Effective-dated, versioned and reproducible; practitioner-reviewed golden cases |
| P5-04 | PPN input/output register | Source-to-tax-register mapping and tax-to-GL reconciliation |
| P5-05 | e-Faktur file adapter | Official XML or prescribed workbook/converter flow validates against current fixtures |
| P5-06 | PPh withholding register | Payer/recipient scenarios and official workflow mapping |
| P5-07 | e-Bupot preparation/export | Only after official format/schema and golden files are verified |
| P5-08 | Coretax result import/reconciliation | Staged, atomic, idempotent, permission-checked and evidence-backed |
| P5-09 | Tax period close | Exceptions, approval, audit package and ledger reconciliation |
| P5-10 | Practitioner acceptance | Written review of rule matrix and representative scenarios |

### P6 — Medical equipment lifecycle

| ID | Deliverable | Acceptance evidence |
|---|---|---|
| P6-01 | Equipment Registry | One-to-one serial linkage, customer/site and lifecycle status |
| P6-02 | Installation and commissioning | Checklist, test results, handover and acceptance |
| P6-03 | Warranty and claims | Entitlement, claim lifecycle and service linkage |
| P6-04 | Preventive maintenance | Schedules, alerts, visit execution and service history |
| P6-05 | Calibration | Certificate, result, standard, next due and alerts |
| P6-06 | Service contracts and SLA | Coverage, response target, billing and profitability |
| P6-07 | Equipment 360 | Receipt-to-customer-to-service history and drill-through |

### P7 — Integrated UAT and production readiness

| ID | Deliverable | Acceptance evidence |
|---|---|---|
| P7-01 | Integrated E2E test pack | Distribution, inventory, finance, tax and equipment scenarios |
| P7-02 | Role-based UAT | Task evidence, defects and signed acceptance |
| P7-03 | Data migration rehearsal | Deduplication and opening stock/AR/AP/GL reconciliation |
| P7-04 | Security review | Least privilege, permission tests, dependency/vulnerability remediation |
| P7-05 | Backup/restore and DR | Restore rehearsal and recovery runbook |
| P7-06 | Load/performance | Agreed concurrency, query and report budgets |
| P7-07 | Operations readiness | Monitoring, alerts, training, support and incident runbooks |
| P7-08 | Go-live authorization | Explicit owner approval; no implicit deployment authorization |

## 4. Test strategy

| Test layer | Purpose | Required evidence |
|---|---|---|
| Static/lint/type checks | Catch syntax and maintainability issues | CI logs |
| Unit tests | Rules, mapping, calculations and pure functions | Deterministic fixtures |
| DocType/controller tests | Server-side validation and lifecycle | Frappe test output |
| Integration tests | ERPNext stock, accounts, payments and tax registers | Disposable-site test results |
| Regression tests | Preserve upstream ERPNext behavior | P1 regression workflow |
| Permission tests | Role/company/branch/warehouse isolation | Positive and negative tests |
| File-format tests | XML/XLSX schema, template and round-trip behavior | Official/sanitized golden fixtures |
| Reconciliation tests | Source documents ↔ stock ↔ GL ↔ tax register | Zero unexplained variance |
| UAT | Real-user workflow acceptance | Recorded task results and sign-off |
| Recovery tests | Backup, restore, migration rollback | Rehearsal report |

## 5. Definition of done

A work package is complete only when:
- The implementation matches an accepted requirement and architecture decision.
- Server-side validation, permissions and audit events are implemented.
- Tests cover positive, negative, correction, cancellation and retry paths as applicable.
- No unexplained GL, stock, tax-register or reconciliation variance remains.
- Documentation and roadmap status are updated in the same reviewed change.
- Known limitations and operational steps are explicit.
- CI passes on the pinned stack.
- No production deployment is implied by a feature-level PASS.

## 6. Release controls

- Development and CI use synthetic data.
- Staging uses sanitized data and official/sanitized tax fixtures.
- Production credentials and tax identities remain in secret/configuration stores, never Git.
- Database migration requires backup and rehearsal.
- Production deployment requires a separate explicit owner authorization after P7 exit.
- A generated Coretax file is not a submitted/accepted tax document; status requires portal evidence.
