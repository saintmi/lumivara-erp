# Lumivara ERP — Roadmap

Last updated: 2026-12-16

## Product objective

Deliver a self-hosted, maintainable ERP for an Indonesian distributor of medical equipment and medical supplies, based on mature open-source ERP capabilities rather than rebuilding a general ERP from scratch.

## Non-negotiable architecture decisions

- Frappe / ERPNext is the leading platform candidate, subject to version, dependency, licensing and functional audit.
- Keep upstream ERPNext core as close to upstream as possible.
- Put distributor-specific functionality in a separate custom Frappe application.
- Keep Indonesia tax localization isolated and pinned to a tested compatible release/commit.
- Use explicit compatibility pins for Frappe, ERPNext, localization and custom apps.
- No production deployment until CI, security, backup/restore, accounting and tax acceptance tests pass.
- Do not treat generated tax XML as proof of successful Coretax submission or acceptance.
- Do not claim CDAKB, AKL/AKD/NIE or other regulatory compliance without a documented requirements mapping and evidence.

## Product domains

### 1. Core distribution

- Customer and supplier master data
- Principal / brand / product relationships
- Quotations, sales orders and purchase orders
- Purchase receipts and supplier invoices
- Delivery notes, sales invoices and returns
- Price lists, customer-specific pricing and discount approvals
- Multi-warehouse inventory and stock transfers
- Receivables, payables, payments and bank reconciliation
- Accounting reports and management dashboards
- User roles, approval workflows and audit trail

### 2. Medical equipment

- Unique serial number and equipment identity
- Supplier-to-customer serial traceability
- Warranty start/end and warranty claims
- Installation and commissioning records
- Handover / acceptance documentation
- Preventive maintenance schedules and service visits
- Calibration schedule, certificates and due-date alerts
- Service contracts / AMC, spare parts and service costing
- Equipment lifecycle and service history

### 3. Medical consumables

- Batch / lot tracking
- Manufacturing and expiry dates
- FEFO picking and expiry alerts
- Recall traceability from supplier receipt to customer delivery
- Return, quarantine, damaged and expired stock workflows
- Unit-of-measure conversions and packaging hierarchy

### 4. Indonesian tax and compliance

- Tax identity data for company, branches and customers
- NITKU / NPWP / NIK handling where applicable
- Tax invoice output and input workflows
- Coretax-compatible export/import, validation and reconciliation
- Numbering, replacement, cancellation and return scenarios
- PPN treatment by transaction and applicable tax rule
- PPh withholding workflows where applicable
- Reconciliation between ERP ledger, tax documents and payment records
- CDAKB operational evidence and medical-device authorization/document tracking

Tax rules must be verified against current official Indonesian regulations and Coretax documentation. The ERP must not hard-code assumptions without effective dates and test cases.

## Delivery phases and gates

### P0 — Repository and supply-chain baseline

- [x] Create project repository.
- [x] Record product scope and architecture principles.
- [ ] Decide repository visibility and branch protection.
- [ ] Identify authoritative upstream repositories and supported release lines.
- [ ] Inventory licenses and notices for every dependency.
- [ ] Define version pinning and update policy.
- **Exit gate:** reproducible dependency matrix, license register and architecture decision record.

### P1 — ERPNext / Frappe fit-gap audit

- [ ] Select candidate Frappe and ERPNext release pair based on supported compatibility.
- [ ] Validate selling, buying, stock, accounting, CRM and multi-warehouse workflows.
- [ ] Validate serial number, batch, expiry, warranty, maintenance and service features.
- [ ] Identify gaps requiring custom app development.
- [ ] Run a complete demo transaction from purchase through customer payment.
- **Exit gate:** signed fit-gap matrix with evidence and no unresolved critical workflow gaps.

### P2 — Indonesia localization and tax validation

- [ ] Inspect Indonesia localization repository, maintainers, release history and open issues.
- [ ] Confirm compatibility with the selected Frappe / ERPNext release.
- [ ] Review source code, data model, permissions, migration paths and XML generation.
- [ ] Test output and input tax documents, returns, replacements, cancellations and reconciliation.
- [ ] Validate exported files against current official Coretax specifications and acceptance process where available.
- [ ] Obtain Indonesian tax practitioner review for tax treatment and accounting mapping.
- **Exit gate:** repeatable test evidence and documented limitations; XML generation alone is not a pass.

### P3 — Custom medical distribution app

- [ ] Define DocTypes and workflows for medical-device master data and authorization documents.
- [ ] Define equipment installation, commissioning, warranty and service processes.
- [ ] Define calibration and certificate tracking.
- [ ] Define consumable batch, FEFO, quarantine and recall processes.
- [ ] Define tender / contract / project sales where required.
- [ ] Add role permissions, approval controls and audit events.
- **Exit gate:** automated tests for the agreed end-to-end scenarios.

### P4 — Production readiness

- [ ] Docker-based reproducible deployment.
- [ ] Secret management and least-privilege configuration.
- [ ] Security review and dependency scanning.
- [ ] Backup and tested restore procedure.
- [ ] Observability, logs and alerting.
- [ ] Performance and concurrency tests.
- [ ] User acceptance testing and migration rehearsal.
- [ ] Tax/accounting sign-off before production.
- **Exit gate:** CI green, restore test passed, critical security findings resolved and business acceptance recorded.

## Required end-to-end acceptance scenarios

1. Purchase a serialized ultrasound unit from a principal, receive it, record its serial number and supplier provenance, sell it to a hospital, deliver it, record installation/commissioning and activate warranty.
2. Schedule and record preventive maintenance and calibration, attach certificates, record service parts and cost, and preserve the complete equipment history.
3. Receive consumables across multiple batches with different expiry dates; allocate and deliver using FEFO.
4. Trace a delivered batch back to supplier receipts and identify all affected customers for a simulated recall.
5. Process customer return, supplier return, credit/debit adjustments and stock quarantine with a complete audit trail.
6. Complete quotation-to-cash and procure-to-pay workflows with correct accounting entries.
7. Generate and reconcile Indonesian tax documents for applicable purchase and sales cases, including exceptional cases.

## Working conventions

- Use pull requests for reviewed changes once branch protection is configured.
- Keep custom functionality outside upstream core wherever feasible.
- Record architecture changes and compatibility changes in this roadmap.
- Every claimed feature must have a test, reproducible demonstration or explicit documented limitation.
- Keep secrets, customer data, tax identifiers and production exports out of Git.

## UX and frontend product direction

### Product decision — Digikes as the UX benchmark

- [x] Set Digikes as the primary reference for user experience and operational flow.
- [x] Set an approximate **90% UX similarity target** as a product direction, not a pixel-perfect or source-code replication requirement.
- [ ] Do not claim the target is achieved until the reference application has been inspected and Lumivara passes documented user-acceptance comparisons.
- [ ] Study the real Digikes Supplier workflows first, because Lumivara serves a medical-equipment and medical-consumables distributor; do not use pharmacy/POS screens as the only reference.
- [x] Capture and inspect seven owner-provided mobile screenshots (home, navigation, product list, cashier and purchase invoice entry); evidence recorded in `docs/SCREEN_INVENTORY.md` and `docs/UX_FRONTEND_SPEC.md`.
- [ ] Obtain official trial/demo access or recordings for Digikes Supplier/PBF. The supplied screenshots show an Apotek THT context and do not validate distributor-specific workflows. Never assume unseen screens or invent workflow details.
- [ ] Record observed screens, navigation, field behavior, table interactions, statuses, validation, approvals and end-to-end task sequences in a UX reference inventory.

### UX principles

- UX is a core product architecture concern and must be designed before feature implementation, not postponed as visual polish.
- Reproduce the useful interaction patterns and workflow clarity of the reference while designing Lumivara's own visual identity and domain model.
- Optimize for fast daily work: clear navigation, low-friction forms, searchable/filterable tables, useful defaults, bulk actions where safe, visible status, actionable validation, contextual history and role-appropriate dashboards.
- Provide responsive layouts for desktop, tablet and mobile; prioritize operational desktop workflows while ensuring mobile monitoring and field-service tasks remain practical.
- Indonesian is the default interface language; keep labels and data structures ready for English where needed.
- Maintain consistent design tokens and reusable frontend components for spacing, typography, color, forms, tables, dialogs, notifications, navigation and responsive behavior.
- Do not copy proprietary source code, assets, branding or protected visual materials. Recreate interaction principles independently.

### Frontend experience architecture

1. **Experience shell:** application navigation, sidebar, global search, workspace switcher, breadcrumbs, notifications, user menu and responsive behavior.
2. **Operational workspaces:** dashboard and task-oriented screens for sales, purchasing, inventory, customers, suppliers and principals.
3. **Finance workspace:** cash/bank, accounts receivable/payable, payment allocation, bank reconciliation, general ledger and financial statements.
4. **Tax workspace:** tax profiles, input/output tax documents, PPN/PPh workflows, corrections/returns/cancellations, Coretax exchange status and reconciliation.
5. **Equipment service workspace:** installed-base register, serial history, installation, warranty, maintenance, calibration, service visits and contracts.
6. **Shared interaction system:** consistent list/detail/form patterns, filters, saved views, approvals, audit history, attachments, exports and permission-aware actions.

ERPNext/Frappe remains the transaction and accounting foundation candidate. The Lumivara frontend/experience layer and custom distributor workflows must be implemented without unnecessary modifications to upstream ERPNext core. Validate the best implementation approach during the fit-gap and technical spike; do not prematurely commit to a separate frontend stack if native Frappe capabilities can meet the UX requirements cleanly.

### UX discovery and acceptance work

- [ ] Obtain legitimate Digikes trial/demo access or sufficient official/user-provided screen recordings and screenshots.
- [x] Inspect available user-provided screenshots: home, navigation drawer, product master, cashier/sales console and purchase invoice entry (mobile; Apotek THT context only).
- [ ] Inspect/validate PBF/PBAK-specific screens: dashboard; customer/supplier; SP/order; purchasing and goods receipt; sales/invoice; batch/expiry inventory; stock transfer/opname; returns; AR/TTF; finance/tax reports; user/role controls; desktop and mobile screens.
- [ ] Map each observed workflow as actor → entry point → steps → validation → status transitions → resulting records.
- [ ] Separately design Lumivara finance and tax flows; do not assume the Digikes reference covers the required accounting depth or Indonesian tax cases.
- [ ] Create screen inventory, navigation map, workflow diagrams and reusable component specification before broad frontend implementation.
- [ ] Build a clickable or working frontend prototype for representative workflows and review it against the reference.
- [ ] Conduct task-based acceptance testing with realistic distributor scenarios and representative users.
- **UX exit gate:** reference evidence captured; key workflows documented; finance and tax journeys included; responsive and permission behavior tested; stakeholders accept the usability and workflow quality. The 90% target is evaluated qualitatively against agreed screens and tasks, not asserted as an unsupported numerical measurement.

