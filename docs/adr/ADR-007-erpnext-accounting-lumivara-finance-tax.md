# ADR-007 — ERPNext Operational ERP with Odoo Accounting & Tax

- Status: Accepted by owner — 2026-12-17
- Decision owner: Lumivara product owner
- Related: ROADMAP.md §13, ARCHITECTURE.md §2/§11, FINANCE_ACCOUNTING_FIT_GAP.md, INDONESIA_TAX_FILE_WORKFLOW.md

## Context

Lumivara requires a mature operational ERP for medical distribution and a distinct accounting/tax workflow with Indonesian localization. The owner selected ERPNext for operational execution and Odoo for accounting and tax. The two systems must have explicit, non-overlapping ownership and a tested integration contract; running both without that contract risks duplicate invoices, payments, stock valuation and GL postings.

ERPNext owns commercial and inventory operations. Odoo owns the sole accounting ledger, AR/AP, payments, bank reconciliation and tax/statutory accounting workflows. Lumivara owns the integration, mapping, reconciliation, exception handling and audit evidence.

## Decision

1. ERPNext remains Lumivara's operational ERP and system of record for commercial and inventory execution.
2. Odoo is the selected accounting and tax platform and the sole GL, AR/AP, payment, bank-reconciliation and statutory accounting/tax system of record.
3. Lumivara owns the ERPNext↔Odoo integration contract, source mapping, idempotency, reconciliation, exception queues and audit evidence.
4. ERPNext must not create a second live accounting ledger. The handling of native ERPNext invoices and stock valuation postings is an explicit P4 design/test gate before production use.
5. EIL is optional reference code, not a required dependency. No EIL installation in clean-core CI. Reuse requires a separate source, license, dependency, hook, DocType, permission, migration and behavior review.
6. Coretax exchange is file-based and workflow-specific. Use XML, official Excel/converter, or another file format only where current official DJP documentation prescribes it. An authorized human performs final import/upload and all portal-side steps. No DJP API or browser automation is in scope.

## Consequences

### Positive
- Clear separation between operational distribution and accounting/tax responsibilities.
- Odoo localization/accounting workflows can be evaluated independently from ERPNext operations.
- One authoritative GL and AR/AP ledger, provided integration safeguards prevent duplicate postings.
- Lumivara integration and reconciliation logic remain under Lumivara source control.

### Trade-offs
- Odoo edition/version, localization modules, license, hosting and Indonesian tax coverage require a formal fit-gap and practitioner review.
- ERPNext-to-Odoo integration introduces synchronization, idempotency, correction, cancellation, retry and reconciliation complexity.
- ERPNext native invoice/stock GL behavior must be disabled, isolated or otherwise controlled without breaking operational stock workflows.
- EIL code cannot be installed wholesale; useful ideas must be audited and reimplemented/adapted carefully with license obligations respected.
- Official Coretax file formats and manual portal steps can change; registry and fixtures need active maintenance.

## Guardrails
- Never create a parallel GL or AR/AP ledger; Odoo is the only live accounting ledger.
- Tax calculations must be reproducible and must not silently alter GL postings.
- Tax-only fields must not become mandatory on unrelated ERPNext core transactions.
- Do not claim a file is submitted/accepted without portal evidence.
- Do not hard-code rates or template structures without current official source and practitioner review.
- No production deployment or migration is authorized by this ADR.

## Verification and follow-up
- P1 clean-core CI run #24 (49913521653) passed the selected install/smoke/procure-to-pay/order-to-cash regression steps; this is not a full accounting/tax sign-off.
- P4: select/verify Odoo edition, version and Indonesian localization; define and test the ERPNext↔Odoo integration contract and golden accounting scenarios in FINANCE_ACCOUNTING_FIT_GAP.md.
- P5: verify Odoo tax/localization coverage, official workflow/format registry, golden files and tax-to-GL reconciliation.
- Keep ROADMAP.md as the authoritative phase/status source.
