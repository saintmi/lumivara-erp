# Lumivara ERP — Architecture

Last updated: 2026-12-17 · Status: Architecture proposal; platform ratification at P1 and frontend ratification at P2 · Maintainer: solution architecture

Companion documents: [ROADMAP.md](../ROADMAP.md) (authoritative project control) · [ERPNext_FIT_GAP.md](ERPNext_FIT_GAP.md) · [UX_FRONTEND_SPEC.md](UX_FRONTEND_SPEC.md) · [SCREEN_INVENTORY.md](SCREEN_INVENTORY.md) · [IMPLEMENTATION_PLAN.md](IMPLEMENTATION_PLAN.md)

This document records the platform decision, system architecture, custom-application structure, data-model ownership, extension strategy, integration boundaries and deployment architecture. Every major decision here must be registered in the ADR index (§11) and reflected in the roadmap before implementation starts.

---

## 1. Scope and constraints

Lumivara ERP is the ERP for an Indonesian distributor of medical equipment (serialized, high-value, service-intensive) and medical consumables (batch/expiry-tracked, FEFO-managed). The architecture must:

1. keep Frappe/ERPNext core as close to upstream as possible (no forks unless a blocker exists);
2. put all Lumivara-specific behavior in a separate custom Frappe app;
3. keep ERPNext as the operational/commercial/inventory system of record and Odoo as the sole accounting/tax platform and GL; EIL is optional ERPNext reference material, never a mandatory dependency;
4. be maintainable and upgradeable (pinned versions, CI against pinned tags, documented extension points only);
5. make tax and accounting behavior explicit, testable and auditable (no unsupported compliance claims).

Full requirement-by-capability mapping with evidence is in the fit-gap document; this document states the architecture that the fit-gap implies.

## 2. Platform, accounting and tax decisions

**Platform:** Frappe Framework + ERPNext v16 line remains the selected candidate, subject to the P1 compatibility evidence and exact version ratification. Do not claim production readiness from a successful CI run alone.

**Accounting decision (owner-confirmed; supersedes the earlier ERPNext-only decision):** ERPNext is the operational ERP and source of truth for commercial execution, stock, batches/serials, delivery and service. Odoo is selected as the accounting and Indonesian tax platform and is the sole General Ledger, AR/AP, payment, bank reconciliation and statutory accounting/tax system of record. No parallel live ledger is permitted.

**Integration boundary — mandatory P4 design gate:** ERPNext emits approved operational events/source-document references to Odoo through a versioned, idempotent integration. Odoo owns accounting documents/postings and tax records. The design must explicitly prevent ERPNext Sales Invoice, Purchase Invoice and perpetual-stock valuation from creating duplicate live GL postings. Decide whether operational invoices remain non-posting/draft in ERPNext, are represented by dedicated operational DocTypes, or use another tested pattern. Do not enable production accounting posting until this is proven with replay, correction, cancellation, partial-delivery, return and reconciliation tests.

Odoo edition/version, Community vs Enterprise, Indonesian localization modules, tax coverage, hosting, security, upgrade policy and license obligations remain verification items; do not claim full Coretax compliance from module availability alone.

**Indonesia tax and Coretax:** Odoo owns tax calculation, tax registers, statutory reporting and supported file preparation after official workflow verification. Coretax exchange remains workflow-specific: use XML, official Excel/converter or another file format only where current official DJP instructions prescribe it. Authorized human portal steps remain the default; no API or automatic submission is assumed. Lumivara owns cross-system mapping, validation, reconciliation, exception UX and audit evidence.

**EIL policy:** ERPNext Indonesia Localization (EIL) is optional source/reference material only. It is not a platform dependency and must not be installed in clean-core CI. Before reusing any code, audit repository provenance, exact tag/commit, license obligations, Python dependencies, hooks, DocType/custom-field changes, permission behavior, migration/uninstall behavior, XML mapping, import behavior and tests. The observed Branch field requirement (branchs_nitku) that broke a standard Purchase Invoice regression is evidence of core workflow coupling and must be isolated or redesigned before any reuse.

**Coretax exchange:** file-based, with a workflow-specific official format. XML is used where the current DJP/Coretax process defines an XML import schema; Excel workbooks and/or DJP converter-generated XML are used where the official procedure prescribes them. Do not treat Excel as a universal upload format. For each supported workflow, record official source, retrieval date, effective period, schema/template version, checksum, fixtures and exact manual steps. An authorized user performs final import/upload, validation, signing and submission as required in Coretax. Lumivara records only evidence-backed status. No DJP/Coretax API, automated browser upload or credential storage is in scope.

**Version policy:** exact tags/commits and runtime versions must be re-verified from official upstream sources and locked in CI/deployment manifests. Candidate version claims below are not ratified merely by this architecture document. Pin changes only through a reviewed compatibility change and regression evidence.

| Component | Repository | Policy | Evidence gate |
|---|---|---|---|
| Frappe Framework | frappe/frappe | Exact v16-compatible tag/commit | P1 install, migration and test |
| ERPNext | frappe/erpnext | Exact v16-compatible tag/commit | P1 install and regression |
| Lumivara app | Lumivara-owned repository | Independently versioned | Unit, integration, permission and upgrade tests |
| EIL | agile-technica/erpnext-indonesia-localization | Optional audit/reference only | No dependency until full source/license/behavior review |
| Deployment base | frappe/frappe_docker | Exact compatible image tags | Reproducible staging build |
| Runtime/database/cache | Python, Node, MariaDB, Redis | Exact versions from pinned Frappe stack | CI and restore rehearsal |

Rationale:
- ERPNext already provides a mature accounting engine. The unresolved work is Indonesia-specific policy, tax workflows, file exchange, reconciliation and user experience.
- A second ERP/ledger would duplicate transaction lifecycles and require cross-system reconciliation for invoices, payments, balances, closing and tax.
- Keeping a single platform reduces operational dependency, hosting complexity and upgrade surfaces while preserving an upgradeable upstream boundary.

---

## 3. Repository and supply-chain layout

Multi-repository layout (the control plane stays separate from code):

| Repository | Content | Rules |
|---|---|---|
| `saintmi/lumivara-erp` (this repo) | Project control plane: ROADMAP, docs/ (architecture, fit-gap, UX spec, screen inventory, implementation plan), ADRs, deployment configs (compose files, env templates), integration-test scenarios, migration/rehearsal scripts | No ERPNext source code committed. Docs are authoritative. |
| `saintmi/lumivara` (to be created, P0) | Custom Frappe app `lumivara` — all Lumivara DocTypes, hooks, workspaces, themes, custom pages | Own repo, own versioning; depends on pinned Frappe/ERPNext only |
| `frappe/frappe`, `frappe/erpnext` | Upstream, consumed as pinned dependencies | No forks. No source copies. If a fork ever becomes necessary, preserve remotes and license notices and record an ADR first. |
| `agile-technica/erpnext-indonesia-localization` | Optional source/reference for audit only | Not installed in clean-core CI or required at runtime; reuse only after license, provenance, hook, DocType and behavior review |
| `frappe/frappe_docker` | Deployment scaffolding | Pinned image tags; compose variants per environment |

Licensing (verified against the source manifests and the pinned EIL LICENSE): Frappe Framework is MIT; ERPNext is GPL-3.0; EIL is AGPL-3.0. Do not describe the stack as having one uniform license. The Lumivara custom app's license and distribution model must be reviewed for compatibility with ERPNext GPL-3.0. If any EIL-derived code is adapted or EIL is deployed, separately assess AGPL-3.0 obligations, including network-use/source-offer implications. Do not assume optional EIL use has no licensing consequences. Preserve all notices and record exact dependency commits, license texts and obligations in the P0 license register. Obtain qualified legal review before external distribution or hosted commercial operation.

## 4. System architecture

```mermaid
flowchart LR
    subgraph Clients
        D[Desktop browser - Desk + Lumivara pages]
        T[Tablet browser]
        M[Mobile browser]
    end
    subgraph Bench["Frappe bench (Docker)"]
        NG[Nginx / reverse proxy]
        W[Web + workers + scheduler]
        subgraph Apps["Installed apps"]
            ERP["ERPNext v16 (Selling, Buying, Stock, Accounts, CRM, Assets, Support/Maintenance, Quality, Projects, Workflow)"]
            TAX["Lumivara Finance & Tax<br/>(Finance Policy, Tax Engine, XML/XLSX adapters)"]
            LV["lumivara (custom app)<br/>equipment, distribution, tax-ops, UX shell"]
        end
        DB[(MariaDB)]
        RC[(Redis cache)]
        RQ[(Redis queue)]
        FS[File storage / attachments]
    end
    subgraph External
        CTX["Coretax DJP portal<br/>(workflow-specific file import and manual portal steps — no API)"]
        EBK["Bank (statement files MT940/CSV)"]
        EML[Email gateway]
        PRT[Thermal/label printers via browser]
    end
    D --> NG
    T --> NG
    M --> NG
    NG --> W
    W --> Apps
    Apps --> DB
    Apps --> RC
    W --> RQ
    Apps --> FS
    TAX -->|workflow-specific XML / XLSX files| CTX
    CTX -->|result/evidence files| TAX
    EBK -->|statement import| W
    W --> EML
    D --> PRT
```

Key properties:

- Single bench, one site, multi-company capable (Company = legal entity; Branch = operational location; tax identity/NITKU is maintained by Lumivara tax profile).
- Default direction is hybrid Desk-first, provisional pending the P2 prototype and ADR-001 ratification. There is no separate frontend service in the baseline proposal.
- Background workers handle stock reposting, scheduled alerts (expiry, calibration, license, reorder), Lumivara XML/XLSX file generation and validation, and email.
- Attachments and generated tax XML live in site file storage, included in backups with the database.

## 5. Custom application structure (`lumivara`)

```
lumivara/
├── hooks.py                     # doc_events, fixtures, schedulers, website routes
├── modules.txt                  # Medical Equipment, Distribution, Indonesia Tax Ops, UX Shell
├── fixtures/                    # custom fields, workflows, roles, workspaces, print formats, UOM
├── medical_equipment/           # module: equipment lifecycle
│   ├── doctype/                 #   Equipment Registry, Installation & Commissioning Record,
│   │                            #   Calibration Record, Service Contract (AMC), Recall Case,
│   │                            #   Equipment Acceptance (handover doc generator)
│   └── report/                  #   equipment history, service costing, calibration due
├── distribution/                # module: distribution UX + process glue
│   ├── doctype/                 #   Customer Qualification (licenses/SIA/IPTK), Stock Hold,
│   │                            #   Item Registration (izin edar/AKL-AKD/NIE)
│   └── report/                  #   FEFO availability, credit-limit exposure, license-expiry watch
├── indonesia_finance_tax/        # module: Lumivara-owned finance policy, tax engine and Coretax file workflows
│   ├── report/                  #   PPN in/out reconciliation, PPh withholding register,
│   │                            #   faktur status dashboard data
│   └── page/                    #   tax ops console (custom page, not a DocType)
├── ux_shell/                    # module: navigation, theme, widgets
│   ├── workspace/               #   Lumivara workspaces (JSON)
│   ├── page/                    #   operational consoles (order entry, GRN, FEFO pick, dashboards)
│   ├── theme/                   #   design tokens as CSS variables, Lumivara branding
│   └── widgets/                 #   KPI cards, status badges, timeline components (frappe-ui based)
├── public/                      # compiled assets, fonts, logo
└── tests/                       # unit + integration tests (see IMPLEMENTATION_PLAN §6)
```

Ownership matrix — where each concern lives:

| Concern | Location | Notes |
|---|---|---|
| GL, AR/AP, payments, bank rec, assets, budgets, financial statements | Odoo Accounting | Sole accounting ledger; configure and validate Indonesian requirements |
| Serial/batch/expiry ledgers, stock valuation, stock reconciliation | ERPNext core (Stock + Serial and Batch Bundle) | Configure; FEFO picking added by custom app |
| Sales/buying transaction chains, workflows, permissions | ERPNext core + Frappe Workflow | Custom fields/validations via lumivara |
| Maintenance visits, maintenance schedules, warranty claims, installation notes | ERPNext core (Maintenance/Support modules) | Extended by lumivara equipment module |
| ERPNext↔Odoo integration, source mapping, idempotency, reconciliation and exception queues | Lumivara-owned Frappe app / integration service | Odoo is sole GL/AR/AP; ERPNext remains operational source; no duplicate postings |
| Indonesian accounting/tax configuration and statutory records | Odoo Accounting + verified Indonesian localization | Verify exact version, edition, modules, official workflows and practitioner acceptance |
| FEFO auto-picking, batch holds, recall cases, customer qualification, equipment registry/calibration/AMC, service costing, tax ops UX | `lumivara` custom app | New DocTypes + hooks |
| e-Bupot and PPh file preparation | Odoo tax/localization workflow, subject to verified capability | Exact file format and manual Coretax steps verified per current official procedure |
| Coretax portal submission | Authorized human performs final import/upload and portal-side steps | No API or automated browser submission in scope |

## 6. Data model

### 6.1 Reused standard DocTypes (core of the model)

- Parties/master: Customer, Supplier, Contact, Address, Item, Item Group, Item Price, Price List, UOM, Brand, Sales Partner/Sales Person, Warehouse, Company, Branch.
- Sales chain: Opportunity, Quotation, Sales Order, Pick List, Delivery Note, Sales Invoice, Sales Return (return flag), Credit Note (via returns), POS not primary.
- Buying chain: Material Request, Request for Quotation, Supplier Quotation, Purchase Order, Purchase Receipt, Purchase Invoice, Purchase Return, Payment Entry.
- Stock: Stock Entry (all purposes), Serial No, Serial and Batch Bundle, Batch, Quality Inspection, Stock Reconciliation, Stock Ledger Entry (ledger), Reorder settings, Stock Repricing.
- Service/support: Maintenance Schedule, Maintenance Visit, Warranty Claim, Installation Note, Issue.
- Finance: GL Entry, Payment Entry, Journal Entry, Bank Transaction + Bank Reconciliation Tool, Asset/Asset Maintenance/Asset Depreciation Schedule, Cost Center, Accounting Dimension, Budget, Period Closing Voucher, Financial Report Template (v16).
- Platform: Workflow, Workflow Action, Notification, Email Account, DocType-level permissions, User, Role, User Permission.

### 6.2 Custom DocTypes (Lumivara app)

| DocType | Purpose | Key relations |
|---|---|---|
| Equipment Registry | Installed-base identity per serialized unit; 1:1 with a Serial No; customer/site location, warranty and AMC status, commissioning date | → Serial No, → Customer, → Item |
| Installation & Commissioning Record | Site survey, install steps, qualification/test results, commissioning date, engineers | → Equipment Registry, → Maintenance Visit/Installation Note |
| Equipment Acceptance | Handover/acceptance document generator (BA Serah Terima) with acceptance status | → Equipment Registry, → Delivery Note |
| Calibration Record | Calibration events and certificates; standard used, result, next-due date, alerting | → Equipment Registry |
| Service Contract | AMC/CMC contract: covered equipment, period, response SLA, value, billing schedule | → Equipment Registry (child table), → Customer |
| Recall Case | Batch/serial recall management: scope generation from traceability, affected customers, disposition | → Batch/Serial No, → Sales Invoice/Delivery Note |
| Stock Hold | Quarantine/hold flag on item+batch(+warehouse) with reason; enforced by stock-movement validation hook | → Batch, → Warehouse |
| Customer Qualification | License/SIA/IPTK documents, expiry dates, facility class; drives transaction-time warnings (Digikes parity) | → Customer |
| Item Registration | Regulatory permits per item: izin edar/AKL/AKD/NIE number, issuer, validity | → Item |

### 6.3 Custom fields on standard DocTypes (fixtures)

- Company/Branch: optional tax identity profile (NPWP/PKP/NITKU) owned by Lumivara; tax-only fields must not become mandatory on unrelated ERPNext transactions.
- Customer: institution class, qualification status (rollup), pricing tier (hospital/clinic/lab/government/retail).
- Item: principal/brand linkage, tracking class (serialized equipment / batched consumable / spare / reagent), default service interval (for PM plans).
- Sales Order / Quotation: tender number, contract reference, project link.
- Delivery Note: vehicle/driver, POD (bukti pengiriman) fields, TTF reference.
- Serial No: link to Equipment Registry, commissioning date.
- Maintenance Visit: service-cost rollup fields, spare-parts consumption via existing items table + Stock Entry link.

### 6.4 Event and background architecture

- `doc_events` hooks: validate stock movements against Stock Hold; block/flag sales to customers with expired licenses or over credit limit (uses ERPNext native credit-limit engine, custom messaging/warning per UX spec); sync Equipment Registry from Serial No status changes; trigger Equipment Acceptance availability after Delivery Note submit.
- Scheduled jobs (scheduler daily): expiry-date alert batches, calibration-due reminders, license-expiry watch, reorder report refresh, Lumivara tax-file export queue and reconciliation monitoring.
- Long-running tasks: Lumivara batch XML/XLSX generation and validation, mass stock reposting (native), recall-scope computation (custom, queued).

## 7. Extension strategy (upgrade safety)

1. Configuration first: DocType customization via fixtures, Workflow, permission queries, Print Formats.
2. Custom fields only — never alter upstream JSON files.
3. Hook-based validation and automation (`doc_events`), whitelisted API methods in the custom app.
4. Where ERPNext behavior must change, use documented override hooks; monkey-patching upstream Python is prohibited.
5. Client-side behavior via app-bundled JS (not site-level Client Scripts) so it is version-controlled and testable.
6. Every release runs the pinned-version CI matrix (see IMPLEMENTATION_PLAN §6) before acceptance; upstream minor bumps are treated as compatibility events with a regression run, not silent updates.

## 8. Security, permissions and audit

- Role-based model: Sales, Sales Manager, Purchasing, Purchasing Manager, Stock Keeper, Service Technician, Service Manager, Accountant, Finance Manager, Tax Officer, Approver (per workflow), System Manager. Role Profiles per job position.
- User Permissions to scope users to company/warehouse/cost center where needed.
- Submittable DocTypes with Workflow states for approvals; cancel/amend rights restricted to manager roles.
- Audit: Frappe Version tracking on all business DocTypes; Access Log enabled for sensitive reports/prints; tax document state changes, calculation versions, export hashes, manual upload attestations and result evidence captured in Lumivara-owned audit records; login/session controls (2FA optional, session timeout per policy).
- Data protection: secrets via environment variables only; no customer/tax identifiers in Git (existing roadmap rule).

## 9. Integration architecture

| Integration | Direction | Mechanism (baseline) | Notes |
|---|---|---|---|
| Coretax — e-Faktur and applicable bulk workflows | Lumivara → Coretax | Generate the exact official XML schema/file where the workflow supports XML; user manually imports/uploads and completes required Coretax steps | No API or automated browser submission. XML generation is not proof of submission or acceptance. |
| Coretax — Excel/converter workflows | Lumivara ↔ user/Coretax | Generate or populate the current official workbook where prescribed; use DJP converter if required; user manually uploads/imports | Excel is not universal. Store template version/hash and golden fixtures. |
| Coretax — result/status evidence | Coretax → Lumivara | User records receipt/reference/status from portal evidence or imports a registered official result file | Never infer accepted/submitted status from an export. |
| PPh/e-Bupot | Lumivara → Coretax | Tax data preparation and workflow-specific file/manual handoff, after current official procedure and tax-practitioner validation | Do not claim an e-Bupot exporter until format and fixtures are verified. |
| Bank | Bank → ERP | Statement file import (MT940/CSV per bank) → Bank Transaction → Bank Reconciliation Tool | Native ERPNext |
| Email/SMS | ERP ↔ parties | Email Account (SMTP), Notification, invitations; SMS via gateway webhook later | Native + optional custom |
| Barcode/label printers | Browser ↔ hardware | Keyboard-wedge scanners + browser print (thermal via queue/print template) | No server integration needed at baseline |
| Government health reporting | ERP → regulator | Exportable report formats; format-specific exporters deferred until official templates are confirmed | No compliance claim; evidence generation only |

---
 
## 10. Deployment architecture

- Docker per `frappe_docker`: compose services for mariadb, redis-cache, redis-queue, backend (gunicorn), websocket, scheduler, nginx; site config via env files.
- Environments: `dev` (local bench), `staging` (customer-acceptance + tax rehearsal), `prod` (hardened, offsite backups). Identical image tags; config differs by env file.
- Backups: nightly `bench backup --with-files` + push to offsite object storage; monthly restore rehearsal (P7 gate).
- Observability: JSON logs (Frappe v16 structured logging), worker failure alerting, uptime probe, slow-query monitoring.
- Performance baseline: sub-second list views on 100k-row ledgers with prepared reports where needed; concurrency test at 50 concurrent users before go-live.

## 11. Architecture decision records (index)

| ADR | Decision | Status |
|---|---|---|
| ADR-000 | Frappe/ERPNext v16 candidate; no forks; exact-tag pinning | Provisional → ratify after P1 install/compatibility PoC |
| ADR-001 | Frontend = hybrid Desk-first default; reconsider scoped SPA only with measured evidence | Provisional → ratify after P2 prototype |
| ADR-002 | ERPNext operational ERP + Odoo sole accounting/tax platform; Lumivara integration/reconciliation; EIL optional reference | Owner-confirmed direction; implementation pending fit-gap and audit |
| ADR-003 | FEFO implemented as custom Pick List logic (native picking has no expiry-based strategy — see fit-gap) | Proposed → validate in P1 spike |
| ADR-004 | Recall scope computed from ERPNext Serial & Batch Traceability report logic, wrapped in Recall Case DocType | Proposed |
| ADR-005 | Workflow-specific official Coretax file formats (XML and/or Excel/converter), manual final Coretax operation; no API | Owner-confirmed direction; format validation pending official fixtures |
| ADR-006 | Equipment lifecycle built on native Serial No + Maintenance/Support DocTypes, extended by Equipment Registry & service DocTypes | Proposed |
| ADR-007 | ERPNext operational ERP; Odoo sole accounting/tax GL; integration prevents duplicate posting | Owner-confirmed direction |

Each ADR becomes a full record under `docs/adr/` when ratified (context, options, consequences, evidence links).
