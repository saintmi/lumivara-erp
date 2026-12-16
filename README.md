# Lumivara ERP

Self-hosted ERP foundation for an Indonesian distributor of medical equipment and medical supplies.

## Product scope

Lumivara ERP is planned on Frappe / ERPNext and supports two product families:

- **Medical equipment:** serial-number traceability, warranty, installation and commissioning, preventive maintenance, calibration records, service visits, spare parts and service history.
- **Medical consumables:** batch/lot traceability, expiry dates, FEFO picking, recall support and stock controls.

Shared workflows include CRM, quotations, sales orders, purchasing, receiving, multi-warehouse inventory, delivery, invoicing, receivables, payables, accounting and Indonesian tax workflows.

## Architecture principles

1. Keep upstream Frappe and ERPNext changes isolated and minimize modifications to their core.
2. Implement distributor-specific workflows in a separately versioned custom Frappe app.
3. Treat Indonesian localization and tax integration as separately audited dependencies.
4. Pin compatible versions and commits; do not track moving branches in production.
5. Make regulatory, tax and accounting behavior explicit, testable and auditable.
6. Do not claim Coretax, CDAKB or other regulatory compliance until verified against authoritative requirements and tested evidence.

## Repository strategy

This repository is the project control plane: roadmap, architecture decisions, deployment configuration and integration tests. The recommended code layout is a multi-repository setup:

- upstream mirror/fork for ERPNext, only if a maintained fork is actually needed;
- separately pinned Frappe Framework dependency;
- separately versioned Indonesia localization dependency;
- a dedicated custom Frappe app for medical distribution.

Do not copy the entire ERPNext source into this repository as an unmanaged snapshot. Preserve upstream remotes and license notices if a fork is created.

## Current status

- Repository initialized.
- Product scope and architecture principles recorded.
- No ERPNext source code imported yet.
- No production deployment or tax-compliance claim made.

See [ROADMAP.md](ROADMAP.md) for the delivery plan and acceptance gates.