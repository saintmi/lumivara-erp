# Lumivara ERP — Master Roadmap

Last updated: 2026-12-16  
Status: **Authoritative project control document**  
Repository: `saintmi/lumivara-erp`  
Product: Self-hosted ERP for an Indonesian medical-equipment and medical-consumables distributor

> **Document authority:** This file is the single source of truth for product scope, delivery phases, priorities, architecture decisions, UX direction, dependencies, acceptance gates and project status. Supporting documents provide detailed specifications and evidence; if they conflict with this roadmap, this roadmap governs until an explicit decision is recorded here and the supporting documents are reconciled.

---

## 1. Executive direction

Build Lumivara on mature Frappe/ERPNext capabilities, extending them through separately versioned Lumivara applications. Do not build a general ERP from scratch and do not fork ERPNext unless a proven blocker makes it unavoidable.

The product must serve two related but distinct product lifecycles:

- **Medical equipment:** high-value, serialised assets sold to hospitals/clinics/labs, requiring supplier-to-customer traceability, installation, commissioning, acceptance, warranty, preventive maintenance, calibration and service history.
- **Medical consumables:** batch/lot-managed stock with manufacturing/expiry dates, FEFO allocation, quarantine/release, returns and rapid recall traceability.

Finance/accounting and Indonesian tax are core product workspaces, not later add-ons. UX and frontend are product architecture and must be designed and tested before broad module implementation.

### Product success principles

1. A user can complete daily work without hunting through unrelated menus or duplicate data entry.
2. Every stock movement preserves the identity and status of the relevant batch or serial.
3. A recall can identify affected stock and customers from traceable records.
4. Commercial documents, stock movements, tax documents and ledger postings reconcile.
5. Operational and finance users see role-appropriate workspaces, actions and exceptions.
6. The system remains upgradeable, testable, auditable and recoverable.

## 2. Non-negotiable constraints

- Keep upstream Frappe/ERPNext close to upstream; custom behavior belongs in Lumivara app(s).
- Pin exact compatible versions before any reproducible build or production deployment; do not follow moving branches in production.
- Treat all release/version claims as candidates until verified in an installable POC and CI.
- Isolate Indonesian tax logic from ERPNext core. Treat Indonesia localization apps as optional, independently audited adapters—not prerequisites for the ERP platform. The baseline Coretax workflow is file-based: generate/validate the applicable official Excel template, then a user uploads it manually in Coretax. Do not build or assume a DJP/Coretax API.
- Separate physical receipt, quality/administrative release and commercial availability where the risk profile requires it.
- Never let expired, quarantined, recalled or otherwise blocked stock be picked by a normal workflow.
- Every approval, override, stock movement, tax change and cancellation must be attributable and auditable.
- No production deployment, production migration or destructive data action is authorized by this roadmap.
- XML/file generation is not proof of Coretax submission or acceptance.
- Do not claim CDAKB, AKL/AKD/NIE or other regulatory compliance without current official requirement mapping and evidence.
- Do not copy Digikes proprietary code, branding or assets.

## 3. Business scope and module map

### 3.1 Shared master data
- Company, branch, warehouse, bin/rack and stock status.
- Customer institutions, sites, contacts, billing/shipping addresses and tax identities.
- Suppliers, principals, manufacturers, brands and authorized product relationships.
- Product/item master, category, UOM/packaging conversions, barcode/GS1 identifiers.
- Customer qualification/licence evidence and supplier/product authorization evidence.
- Price lists, customer-specific/contract pricing, payment terms and credit limits.

### 3.2 Distribution operations
- CRM, leads, opportunities, quotations and tender/project pipeline.
- Purchase requests, RFQs, supplier quotations, purchase orders.
- Goods receipt, inspection, batch/serial capture, quarantine and release.
- Supplier invoices, landed/other costs and supplier returns.
- Sales orders / Surat Pesanan, allocation, picking, delivery / Surat Jalan.
- Sales invoices, returns/credit notes, collections and customer statements.
- Multi-warehouse stock, transfer, stock opname, adjustments and replenishment.
- Consignment and loaner stock only after business rules are confirmed; do not silently assume ordinary warehouse stock is sufficient.

### 3.3 Consumables controls
- Batch/lot, manufacturing date, expiry date and supplier provenance.
- FEFO allocation with explainable overrides and audit records.
- Remaining-shelf-life rules by product/customer where required.
- Quality hold, quarantine, release, damage, expiry and disposal.
- Forward/backward traceability and recall cases with affected-customer acknowledgement.

### 3.4 Medical equipment lifecycle
- Serial number and installed-base/equipment registry.
- Supplier-to-customer serial traceability.
- Installation, commissioning, handover and acceptance.
- Warranty dates, claims and service entitlements.
- Preventive maintenance schedules, service visits and service reports.
- Calibration schedules, certificates, results and due alerts.
- AMC/service contracts, SLA, spare parts, labor/travel cost and service profitability.
- Complete equipment 360 history.

### 3.5 Finance and accounting
- Chart of accounts, general ledger, dimensions, cost/profit centers and projects.
- AR/AP, aging, collections, payment allocation and supplier payments.
- Cash/bank, bank statement import and reconciliation.
- Journal entries, period closing, fixed assets and depreciation.
- Budget controls, financial statements and management reporting.
- Reconciliation between sales/purchase documents, stock valuation, tax records and GL.

### 3.6 Indonesia tax and compliance operations
- NPWP/NIK and NITKU identity data where applicable.
- PPN input/output, tax templates and effective-dated tax rules.
- Coretax-compatible e-Faktur export/import/status reconciliation.
- Replacement, cancellation, return and correction scenarios.
- PPh withholding workflows and e-Bupot operational handling.
- Tax register, tax period close and ledger-to-tax reconciliation.
- CDAKB/authorization/document evidence tracking; evidence management is not a compliance certification.

### 3.7 Cross-cutting platform
- Role-based access, data scoping and approval workflows.
- Audit trail, document timeline, attachments and print formats.
- Notifications and exception queues.
- Indonesian-first UI, English-ready terminology.
- Search, saved filters, dashboards, reports and exports.
- Responsive desktop/tablet/mobile experience.

## 4. UX product direction — mandatory design constraint

### 4.1 Reference strategy

**Digikes Supplier/PBF is the primary workflow benchmark**, with an approximate target of 90% similarity in workflow quality and usability for comparable distribution tasks. This is not pixel-perfect replication and is not a claim that the target has already been achieved.

Seven screenshots supplied by the owner on 2026-12-16 show an Apotek THT account, not a verified Supplier/PBF account. They provide direct evidence for shared shell, navigation drawer, product list, cashier/sales console and purchase-invoice patterns only. The captured patterns and limitations are catalogued in [SCREEN_INVENTORY.md](docs/SCREEN_INVENTORY.md).

### 4.2 Additional online UX research

Use these sources as design references, not as proof that Lumivara has implemented their features:

- **Frappe Desk and Workspaces:** metadata-driven list/form/report views, persistent module navigation, workspace shortcuts, charts, number cards and quick lists. Prefer native capabilities where they meet the usability requirement. [Desk](https://docs.frappe.io/framework/user/en/desk), [Workspaces](https://docs.frappe.io/framework/user/en/desk/navigation/workspace), [Sidebar](https://docs.frappe.io/framework/user/en/desk/navigation/sidebar).
- **Frappe v16 mobile/report direction:** recent release notes describe split-view document/file handling, report print preview and mobile improvements including bottom navigation/filter sheets and infinite scrolling. Verify availability on the exact pinned build before relying on any feature. [v16.60 release overview](https://frappe.io/blog/product-updates/announcing-framework-erpnext-and-frappe-hr-v1660).
- **Odoo view patterns:** form, list, search, kanban, graph, pivot, calendar and other views illustrate choosing a visualization based on task rather than forcing every workflow into one table. [Odoo view records](https://www.odoo.com/documentation/18.0/id/developer/reference/user_interface/view_records.html).
- **Medical distribution workflows:** industry references repeatedly emphasize preserving lot/serial identity from receiving through customer delivery, expiry/FEFO, quarantine/release, recall, scanning and consignment visibility. These are process-design signals to validate against Lumivara's actual operations, not features to copy uncritically. [GS1 Healthcare Reference Book](https://www.gs1uk.org/sites/default/files/gs1_hc_reference_book_22-23.pdf), [medical distribution workflow reference](https://mtcsys.sg/medical-distribution/), [medical device inventory workflow reference](https://www.intellilogic.ai/features/inventory).

### 4.3 UX principles and screen rules

- Search-first navigation and master-data screens; grouped modules with role-aware visibility.
- Role-based home workspaces: executive, sales, purchasing, warehouse, service, finance, tax and administrator.
- Consistent persistent shell: global search, breadcrumbs, notifications, user context and quick-create actions.
- List screens: useful default columns, visible search/filter/sort, saved views, safe bulk actions, export/print and clear empty/loading/error states.
- Transaction screens: clear header fields, item-entry grid, separate totals/charges, stock/credit/tax status, validation before submit and visible linked documents.
- Receiving screens capture batch/expiry/serial at the point of physical receipt; quarantine/release state must be visible.
- Picking screens recommend FEFO lots, show why a lot is selected, block invalid stock and log authorized overrides.
- Equipment screens prioritize serial identity, customer/site, warranty, service due and complete history.
- Finance screens prioritize balances, aging, due dates, allocation, reconciliation differences and drill-through to source documents.
- Tax screens show period, tax category, document lifecycle, export/import state, exceptions and reconciliation; never display “submitted/accepted” without verifiable status evidence.
- Approvals use a focused queue with amount/risk/context, linked source documents and mandatory rejection/override reasons.
- Use responsive adaptation intentionally: desktop dense tables; tablet split/stacked layouts; mobile task-oriented screens for scanning, field service and approvals. Do not blindly copy horizontal scrolling.
- Every KPI must drill down to a filtered record list; no dead-end dashboard metrics.
- Indonesian terminology first; maintain a controlled glossary for SP, PO, GRN/penerimaan, SJ, faktur, TTF, batch/lot, serial and tax terms.
- Accessible contrast, keyboard support, visible focus, touch targets and clear status semantics are required.
- Lumivara owns its design tokens and visual identity. Digikes is a workflow reference, not a color/branding template.

### 4.4 Frontend architecture decision

**Default direction: hybrid, Desk-first, provisional pending P2 prototype.**

- Native Frappe Desk for standard records, forms, lists, reports, attachments, print, permissions and timelines wherever fit is adequate.
- Lumivara custom Frappe workspaces/theme for role-based navigation and dashboards.
- Purpose-built custom Frappe pages for high-frequency or domain-specific consoles (sales order entry, GRN/batch capture, FEFO pick, service execution, finance/tax exception queues).
- No separate SPA by default. Reconsider a separate frontend only for a specific workflow where a working prototype proves the hybrid cannot meet agreed usability/performance/accessibility requirements; require an ADR and cost/maintenance analysis.
- Do not treat “hybrid selected” as final implementation proof until P2 spike and prototype pass.

## 5. Platform and architecture direction

### 5.1 Platform
Frappe Framework + ERPNext v16 line is the **preferred candidate**, not yet a production pin. The candidate versions recorded in ARCHITECTURE.md must be rechecked for current compatibility, supported Python/Node/database versions, app dependencies, migration behavior and CI before P1 exit.

Indonesia tax candidate strategy: do not make EIL a mandatory platform dependency. EIL may be retained only as an optional reference/adapter after independent review. Tax rules, mapping and Coretax spreadsheet generation must be isolated in a Lumivara-owned tax adapter so that ERPNext core remains installable and testable without EIL. The baseline Coretax process is export-to-official-Excel-template, human review, manual upload in Coretax, then manual/imported reconciliation of resulting status or reference data. No DJP/Coretax API is assumed or planned.

### 5.2 Repository boundaries
- `saintmi/lumivara-erp`: project control plane, roadmap, architecture, fit-gap, UX references, ADRs, test plans and deployment/rehearsal configuration.
- Separate custom Frappe app repository (planned): Lumivara DocTypes, hooks, workspaces, pages, reports and tests.
- Upstream Frappe/ERPNext remain external pinned dependencies; do not copy full upstream source into this control-plane repository.
- Indonesia localization remains separately pinned and tested.
- Fork upstream only when a documented blocker cannot be solved via supported extension points.

### 5.3 Architecture safeguards
- ERPNext remains system of record for commercial, inventory and accounting transactions unless an ADR justifies otherwise.
- Do not duplicate native DocTypes or GL logic without fit-gap evidence.
- Custom app owns distributor domain logic and UX.
- All critical validations execute server-side; client UI is not a security boundary.
- Permissions must be tested by role and document ownership/branch scope.
- Integrations need idempotency, retry/error queues, reconciliation and audit logs.
- Data migration needs mapping, deduplication, opening-balance reconciliation and rollback rehearsal.

## 6. Unified delivery phases

The phase names below are authoritative. Supporting documents must use these phase IDs only. A feature may have dependencies in an earlier phase, but its acceptance owner is the phase shown here.

### P0 — Governance and repository baseline
- [x] Initialize repository, README and initial product scope.
- [x] Create architecture, fit-gap and UX baseline documents.
- [x] Capture owner-provided Digikes screenshots and inventory.
- [ ] Configure branch protection, review policy and repository access.
- [ ] Establish ADR register and decision owner.
- [ ] Establish license/dependency register and secret-handling policy.
- **Exit:** authoritative docs aligned; no contradictory phase/architecture claims; repo governance agreed.

### P1 — Platform compatibility and ERPNext proof

**Live status (2026-12-17):** [run 49908115848](https://github.com/saintmi/lumivara-erp/actions/runs/49908115848) confirms pinned Frappe bench initialization, ERPNext/EIL installation, migrations, EIL asset build and P1 smoke assertions all pass. The EIL standalone diagnostic reports 14 passed / 14 failed. Full site-integrated test discovery then fails before executing tests because the pinned upstream EIL `tests/test_utils.py` replaces both `sys.modules['frappe']` and `sys.modules['frappe.utils']` with a `MagicMock` at import time. This pollutes the Frappe test runner and makes a later import of the real, present `frappe.utils.xlsxutils` fail with "'frappe.utils' is not a package". This is upstream test isolation damage, not a missing Frappe v16 module. The same diagnostic also shows stale legacy module patch paths, mocked behavior assertions and an outdated DocType expectation. Corrective workflow [commit d4f69f5](https://github.com/saintmi/lumivara-erp/commit/d4f69f5023862e90414962758d82345d03af48f2) keeps the upstream suite visible but non-gating and replaces full-app discovery with an isolated site-integrated install test module; it also retains installation of `freezegun~=1.5.5` before ERPNext regression. A fresh CI run and evidence review are required. P1 remains open; do not ratify version pins yet.

- [x] Create reproducible disposable CI harness with pinned source references and test artifact collection.
- [ ] Re-verify candidate Frappe/ERPNext/EIL versions from official repositories and compatibility metadata.
- [ ] Build disposable development/staging bench using pinned candidate versions.
- [ ] Install ERPNext and EIL; run migrations, smoke tests and CI.
- [ ] Prove core flows: customer/supplier/item, PO, receipt, batch/serial capture, SO, delivery, invoice, payment, GL.
- [ ] Verify serial/batch traceability and inspect FEFO behavior; record exact native gap.
- [ ] Verify EIL tax fields, XML/export/import behavior and permissions.
- [ ] Record licensing, upgrade and deployment compatibility.
- **Exit:** reproducible install; compatibility matrix; core transaction PoC; test evidence; unresolved critical blockers listed with owner.

### P2 — UX discovery, product specification and frontend prototype
- [ ] Obtain Digikes Supplier/PBF access or adequate user-provided screen recordings for distributor-specific workflows.
- [x] Capture shared-shell and selected transaction patterns from seven Apotek THT screenshots.
- [ ] Map actors, tasks, entry points, fields, validations, status transitions, exceptions and outputs for core journeys.
- [ ] Benchmark relevant Frappe Desk, Odoo and medical-distribution workflow patterns; distinguish observed, documented, inferred and unverified evidence.
- [ ] Finalize navigation map, role workspaces, screen inventory, page templates, design tokens and responsive rules.
- [ ] Prototype at minimum: purchase receipt/GRN, sales order, FEFO pick, finance receivable/collection, tax document queue, equipment 360.
- [ ] Test the hybrid Desk-first architecture with representative users and realistic data.
- [ ] Finalize ADR-001 only after prototype comparison; reconsider separate SPA only with measured evidence.
- **Exit:** screen/workflow specifications approved; prototype passes task review; frontend architecture decision recorded; no PBF-critical unknown disguised as a requirement.

### P3 — Core distribution and inventory
- [ ] Configure master data, CRM, customer/supplier/principal, price lists and customer-specific pricing.
- [ ] Configure procure-to-pay operational chain: request/RFQ/PO → receipt → inspection/hold/release → supplier invoice.
- [ ] Configure quote/order-to-cash chain: quotation/SP → credit/qualification check → allocation → delivery → invoice → return.
- [ ] Implement batch/lot and serial capture policy at receipt and every stock movement.
- [ ] Implement custom FEFO allocator and audited override if P1 confirms native gap.
- [ ] Implement expiry alerts, quarantine/release, damage/expiry disposal and recall case.
- [ ] Implement multi-warehouse, transfers, opname, UOM conversions and barcode workflows.
- [ ] Validate consignment/loaner requirements before implementation; scope only confirmed business cases.
- **Exit:** tested end-to-end distribution flows; batch/serial traceability; FEFO/hold/recall controls; role permissions and audit trail.

### P4 — Finance and accounting
- [ ] Finalize Indonesian chart of accounts and accounting policy with finance owner/practitioner.
- [ ] Configure AR/AP, payment terms, credit controls, allocation, cash/bank and bank reconciliation.
- [ ] Configure GL, dimensions, cost centers, branches, projects, fixed assets and depreciation as applicable.
- [ ] Configure stock valuation, landed costs and purchase/sales tax account mapping.
- [ ] Build finance workspaces, aging/collection queues, reconciliation exceptions and management reports.
- [ ] Test complete accounting postings for purchases, sales, returns, discounts, landed costs, stock adjustments, payments and period close.
- **Exit:** signed accounting mapping; reconciled transaction-to-GL tests; finance users accept workflows and reports.

### P5 — Indonesian tax and regulatory evidence
- [ ] Define a Lumivara-owned, independently testable tax adapter; do not require EIL to install for ERPNext core operation.
- [ ] Map NPWP/NIK/NITKU and company/branch tax profiles without imposing unverified mandatory fields on unrelated ERPNext workflows.
- [ ] Validate PPN input/output cases, effective-dated rates, DPP/discount/rounding rules and applicable tax categories with a qualified Indonesian tax practitioner.
- [ ] Obtain the current official Coretax Excel templates and build versioned workbook import/export adapters; preserve sheet names, headers, data types, code lists, formulas and required validations exactly.
- [ ] Implement pre-export validation, row-level error reports, preview/review, export evidence and reproducible XLSX generation; user manually uploads the workbook to Coretax.
- [ ] Support manual recording/import of Coretax-generated references/statuses where available; never label a workbook as submitted or accepted without user-provided evidence.
- [ ] Validate returns, replacements, cancellations and correction scenarios using the official manual workflow.
- [ ] Define PPh withholding categories and the relevant official spreadsheet/template handoff and reconciliation.
- [ ] Build tax operations queue, tax-period close, exception reporting and tax-to-GL reconciliation.
- [ ] Map CDAKB and authorization/document evidence requirements to records, owners, due dates and audit trail; obtain regulatory review.
- **Exit:** practitioner-reviewed tax matrix; official-template fixture tests; repeatable XLSX round-trip/validation tests; reconciled tax-to-GL evidence; manual steps and limitations documented. No API assumption or unsupported compliance claim.

### P6 — Medical equipment lifecycle
- [ ] Define Equipment Registry linked to Serial No and customer/site.
- [ ] Implement installation, commissioning, handover and acceptance.
- [ ] Implement warranty registration, claims and service entitlement.
- [ ] Implement PM schedules, maintenance visits and service execution UI.
- [ ] Implement calibration records, certificates and due alerts.
- [ ] Implement AMC/service contracts, SLA, spare-part consumption and service costing.
- [ ] Build Equipment 360 history and customer/site installed-base reports.
- **Exit:** complete serialized equipment lifecycle test from receipt to delivery, installation, warranty, service and calibration.

### P7 — Integrated UAT, migration rehearsal and production readiness
- [ ] Run integrated end-to-end scenarios across distribution, inventory, finance, tax and equipment.
- [ ] Conduct role-based UAT and task-based UX acceptance against the approved screen inventory.
- [ ] Target ≥90% of agreed comparable Digikes workflow checklist as Met, with no critical safety/accounting/tax gap; record evidence, not assertion.
- [ ] Perform data migration rehearsal, opening stock/serial/batch and AR/AP/GL reconciliation.
- [ ] Security review, least privilege, permission tests, dependency scanning and vulnerability remediation.
- [ ] Backup/restore rehearsal, disaster recovery, monitoring, alerting and incident runbooks.
- [ ] Load/performance/concurrency tests and operational support/training.
- [ ] Obtain business, finance, tax and technical sign-off.
- **Exit:** CI green; no unresolved critical/high security issue; restore proven; reconciliations pass; UAT signed; production go-live explicitly authorized by owner.

### Post-MVP — Deferred enhancements
- AI/OCR for Surat Pesanan and supplier invoices, only after deterministic workflows and field validation are stable.
- Automated Coretax submission is out of scope. Reconsider only if the owner explicitly changes the requirement and a supported official interface is demonstrated.
- Advanced demand forecasting, AI reorder suggestions, route optimization, customer portal and mobile offline support.
- Advanced consignment, loaner tray, cold-chain and GS1/UDI integrations where confirmed by actual business requirements.
- Dark mode and cosmetic refinements beyond accessibility and usability requirements.

## 7. Required end-to-end acceptance scenarios

1. **Procure consumables:** approved supplier → PO → physical receipt → batch/expiry capture → quality hold/release → supplier invoice → AP/GL.
2. **Sell consumables:** customer qualification and credit check → SP/SO → contract price → FEFO allocation → delivery with batch detail → sales invoice → tax → receipt/AR.
3. **Recall:** select batch → trace receipt and all stock movements → identify all customers and quantities → quarantine remaining stock → issue customer notifications/acknowledgements → close with audit evidence.
4. **Equipment lifecycle:** receive serialized device → record principal/supplier provenance → sell/deliver to hospital → install/commission → handover → warranty → PM/calibration → service claim and cost history.
5. **Returns:** customer/supplier return with batch/serial identity, inspection, quarantine, credit/debit adjustment, stock and GL effects.
6. **Finance close:** AR/AP aging, cash/bank reconciliation, stock valuation, journals, tax-to-GL reconciliation and period close.
7. **Tax lifecycle:** input/output tax, XML export, manual Coretax submission handoff, status import, correction/return/replacement and reconciliation.
8. **Permissions:** sales, warehouse, service, finance, tax, manager and administrator can only perform permitted actions; overrides require reason and audit event.

## 8. UX acceptance measurement

The 90% target is evaluated as workflow-quality similarity, not visual cloning:

- Checklist rows for navigation, screen structure, transaction steps, defaults, validation, status, exception handling and drill-through are rated Met / Partial / Missing with evidence.
- At least 90% of agreed comparable Digikes Supplier tasks should be rated Met before claiming target achieved.
- Critical medical inventory controls, financial correctness, tax correctness, permissions and auditability are hard gates; a high UX score cannot compensate for failure.
- Task completion time, first-pass error rate, support-free completion and user feedback are measured per role.
- Test desktop, tablet and mobile for the workflows assigned to each device.
- Record screen recordings/test results and unresolved friction in a UX acceptance report.

## 9. Risk register and decision controls

| Risk | Control / evidence required | Owner / gate |
|---|---|---|
| ERPNext version incompatibility | Installable pinned-stack POC and CI | P1 |
| EIL tax gaps or upgrade risk | Source/release audit, tax matrix, practitioner review | P1/P5 |
| FEFO not natively enforced | P1 behavior test; custom allocator and negative tests | P1/P3 |
| Quarantined/expired stock picked | Server-side stock eligibility enforcement and bypass tests | P3 |
| UX based on pharmacy-only screenshots | Obtain PBF/PBAK evidence; mark unknowns explicitly | P2 |
| Hybrid frontend over-customization | Native-first rule; prototype and ADR escalation gate | P2 |
| Inaccurate accounting postings | Transaction-to-GL test pack and finance sign-off | P4 |
| False tax/regulatory compliance claims | Official rules, practitioner/regulatory review, evidence | P5 |
| Incomplete recall traceability | Mock recall test from supplier lot to customer | P3 |
| Production data loss | Backup restore and migration rehearsal | P7 |

### ADR index (authoritative status)
- ADR-000 Platform/version: **provisional candidate**; ratify only after P1.
- ADR-001 Frontend: **hybrid Desk-first default, provisional**; ratify after P2 prototype.
- ADR-002 Indonesia tax: **file-based manual Coretax workflow; EIL is optional and non-blocking, pending P5 fit-gap review**.
- ADR-003 FEFO: custom allocator only if P1 proves native gap; validate at P1/P3.
- ADR-004 Recall: use native traceability source data plus Lumivara Recall Case; validate at P3.
- ADR-005 Coretax exchange: **official Excel template generation + manual Coretax upload; no API integration**.
- ADR-006 Equipment lifecycle: native serial/maintenance capabilities plus Lumivara registry/service extensions; validate at P6.

## 10. Supporting document register

| Document | Purpose | Authority |
|---|---|---|
| [README.md](README.md) | Project introduction and repository boundaries | Summary only; this roadmap governs |
| [ARCHITECTURE.md](docs/ARCHITECTURE.md) | Detailed platform, app boundaries, data model, integrations and ADR rationale | Technical detail; must align with this roadmap |
| [ERPNext_FIT_GAP.md](docs/ERPNext_FIT_GAP.md) | Requirement-by-requirement native/config/custom/integration/gap mapping | Evidence matrix; must align with phase IDs here |
| [UX_FRONTEND_SPEC.md](docs/UX_FRONTEND_SPEC.md) | UX principles, shell, frontend architecture, design tokens, page templates and interaction rules | UX specification; must align with P2/P7 gates |
| [SCREEN_INVENTORY.md](docs/SCREEN_INVENTORY.md) | Evidence-based reference screen inventory | UX evidence only |
| [IMPLEMENTATION_PLAN.md](docs/IMPLEMENTATION_PLAN.md) | Detailed build tickets, role matrix and test execution plan | Execution detail; subordinate to this roadmap |
| [INDONESIA_TAX_FILE_WORKFLOW.md](docs/INDONESIA_TAX_FILE_WORKFLOW.md) | Official-template registry, Excel validation/export, manual Coretax handoff and audit workflow | P5 tax specification; requires official template fixtures and practitioner review |
| ADR files (planned) | Decision context and alternatives | A decision is active only when referenced/ratified here |

**Document maintenance rule:** when scope, phase, version, frontend architecture, tax approach or acceptance criteria change, update this roadmap first or in the same reviewed change as the supporting document. Never leave contradictory phase labels or “selected” decisions in companion docs.

## 11. Working conventions

- Work in small, reviewable commits; avoid unnecessary branches and duplicate documentation.
- No feature is “done” without a reproducible test/demo and documented limitation.
- Keep roadmap status checkboxes current; do not mark a gate complete based only on a written proposal.
- Record source URLs, version/tag, retrieval date and exact evidence for external claims.
- Separate facts observed in product screens from vendor marketing claims and our design inference.
- Keep secrets, customer data, tax identifiers and production exports out of Git.
- Do not start broad implementation before P1 and P2 gates pass.


## 12. Decision update — Coretax file-based workflow (2026-12-17)

**Owner-confirmed decision:** Coretax/DJP integration is file-based for Lumivara. The system will prepare data in the official Excel template format; an authorized user reviews and uploads the workbook manually in Coretax. Do not design, implement, test, or document a presumed DJP API. Do not display “submitted”, “accepted”, or “approved” merely because a workbook was generated.

**Architecture consequences**
- ERPNext remains the operational/accounting system of record.
- Indonesia tax calculation and Coretax workbook mapping are isolated behind a Lumivara-owned tax adapter.
- EIL is not a required dependency for platform installation, P1 CI, or core ERP workflows. Its code may be audited as a source of reusable ideas, but no EIL capability is accepted without independent evidence.
- Use versioned official Excel templates as fixtures. A template revision change must be detectable and reviewed; do not silently map columns by approximate header matching. Detailed specification: [INDONESIA_TAX_FILE_WORKFLOW.md](docs/INDONESIA_TAX_FILE_WORKFLOW.md).
- Export pipeline: select period and records → validate tax identity/classification/rates → calculate/reconcile DPP/PPN/PPh → render exact official workbook → produce row-level validation report → user review/download → manual upload in Coretax → record resulting receipt/reference/status manually or by importing an official result file if one is provided.
- Preserve source-document links, template version/hash, generation timestamp, actor, validation output and exported file metadata in the audit trail.
- No automatic browser upload, API calls, credential storage or claims of DJP acknowledgement.

**P1 CI finding from run 49909609443**
- Frappe init, ERPNext install, EIL install/migration/build, P1 smoke assertions, isolated EIL integration test and the first six ERPNext regression modules passed.
- The Purchase Invoice regression then failed because EIL made the Branch field branchs_nitku mandatory; the upstream ERPNext test fixture creates a Branch without that Indonesia-specific value. This demonstrates that the EIL app changes baseline ERPNext behavior and must not be a mandatory platform dependency.
- Completed isolation changes: workflow commit [5fef239](https://github.com/saintmi/lumivara-erp/commit/5fef239635ee00812463974a28858dddd4372fcf), core-only smoke test commit [5cc2520](https://github.com/saintmi/lumivara-erp/commit/5cc25208f7263168797a46783c4197e801dd5eb3), and validation report commit [734c6e2](https://github.com/saintmi/lumivara-erp/commit/734c6e26da9bf10d150aae3fa3b39c9624ee7f37). Clean-core CI rerun [49913521653](https://github.com/saintmi/lumivara-erp/actions/runs/49913521653) is now in progress; evaluate tax adapters separately in P5.
