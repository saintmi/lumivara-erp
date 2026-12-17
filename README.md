# Lumivara ERP

Self-hosted ERP foundation for an Indonesian distributor of medical equipment and medical supplies.

## Product scope

Lumivara ERP is planned on Frappe / ERPNext and supports two product families:

- **Medical equipment:** serial-number traceability, warranty, installation and commissioning, preventive maintenance, calibration records, service visits, spare parts and service history.
- **Medical consumables:** batch/lot traceability, expiry dates, FEFO picking, recall support and stock controls.

Shared workflows include CRM, quotations, sales orders, purchasing, receiving, multi-warehouse inventory, delivery, invoicing, receivables, payables, accounting and Indonesian tax workflows. ERPNext is the operational/commercial/inventory system of record; Odoo is the selected sole accounting and tax platform/GL. Lumivara owns the ERPNext↔Odoo integration, reconciliation, operational UX and audit evidence.

## Architecture principles

1. Keep upstream Frappe and ERPNext changes isolated and minimize modifications to their core.
2. Implement distributor-specific workflows in a separately versioned custom Frappe app.
3. Treat Indonesian tax localization as Lumivara-owned extensions; EIL is optional reference code only, never a required platform dependency.
4. Keep one General Ledger and one AR/AP ledger in Odoo; ERPNext remains operational and must not create duplicate live accounting postings.
5. Use the exact official Coretax file format per workflow (XML, Excel/converter, or other documented format); manual final Coretax operation, no presumed API.
6. Pin compatible versions and commits; do not track moving branches in production.
7. Make regulatory, tax and accounting behavior explicit, testable and auditable.
8. Do not claim Coretax, CDAKB or other regulatory compliance until verified against authoritative requirements and tested evidence.

## Repository strategy

This repository is the project control plane: roadmap, architecture decisions, deployment configuration and integration tests. The recommended code layout is a multi-repository setup:

- upstream mirror/fork for ERPNext, only if a maintained fork is actually needed;
- separately pinned Frappe Framework dependency;
- separately versioned Lumivara-owned Indonesia Finance & Tax extensions; EIL remains optional audit/reference material only;
- a dedicated custom Frappe app for medical distribution, Finance Policy and Tax Engine.

Do not copy the entire ERPNext source into this repository as an unmanaged snapshot. Preserve upstream remotes and license notices if a fork is created.

## Current status

- Repository initialized.
- Product scope and architecture principles recorded.
- No ERPNext source code imported yet.
- No production deployment or tax-compliance claim made.

See [ROADMAP.md](ROADMAP.md) for the delivery plan and acceptance gates. See [P1 Platform Validation](docs/P1_PLATFORM_VALIDATION.md), [Finance & Accounting Fit-Gap](docs/FINANCE_ACCOUNTING_FIT_GAP.md), [Indonesia Tax File Workflow](docs/INDONESIA_TAX_FILE_WORKFLOW.md) and [ADR-007](docs/adr/ADR-007-erpnext-accounting-lumivara-finance-tax.md) for the current implementation evidence and finance/tax decisions.