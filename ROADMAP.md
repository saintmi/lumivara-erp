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