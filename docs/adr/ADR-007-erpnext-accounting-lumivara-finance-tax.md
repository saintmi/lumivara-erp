# ADR-007 — ERPNext Native Accounting with Lumivara-owned Finance & Tax

- Status: Accepted by owner — 2026-12-17
- Decision owner: Lumivara product owner
- Related: ROADMAP.md §13, ARCHITECTURE.md §2/§11, FINANCE_ACCOUNTING_FIT_GAP.md, INDONESIA_TAX_FILE_WORKFLOW.md

## Context

Lumivara needs mature accounting and Indonesian tax/reporting while remaining self-hosted, source-controlled, extensible and independent of mandatory third-party tax vendors. Odoo was considered because of its Indonesia localization and Coretax file capabilities. However, operating ERPNext and Odoo together would create two ERP runtimes and risk duplicate master data, invoice lifecycles, AR/AP, payments, ledger balances, period close and reconciliation.

ERPNext already contains a mature native double-entry accounting engine and standard financial workflows. The outstanding work is to verify Indonesian distribution accounting policy and build the Indonesia-specific finance/tax layer, not to replace the accounting engine.

## Decision

1. ERPNext remains Lumivara's ERP platform and sole accounting system of record.
2. ERPNext native Accounting/General Ledger remains the only GL and AR/AP ledger.
3. Lumivara will own the Indonesia Finance Policy, Tax Engine, tax registers/subledgers, validation, reporting, Coretax file adapters, reconciliation and audit evidence as separately versioned Frappe extensions.
4. Odoo is not a production/runtime dependency, second ERP or parallel accounting ledger. It may be researched as a UX/process reference only.
5. EIL is optional reference code, not a required dependency. No EIL installation in clean-core CI. Reuse requires a separate source, license, dependency, hook, DocType, permission, migration and behavior review.
6. Coretax exchange is file-based and workflow-specific. Use XML, official Excel/converter, or another file format only where current official DJP documentation prescribes it. An authorized human performs final import/upload and all portal-side steps. No DJP API or browser automation is in scope.

## Consequences

### Positive
- One ledger and one accounting source of truth.
- No cross-ERP invoice/payment/GL synchronization.
- Lower runtime, hosting, upgrade and operational complexity.
- Lumivara-specific logic and UX remain under Lumivara source control.
- ERPNext core can remain close to upstream and independently tested.

### Trade-offs
- Lumivara must perform a rigorous native accounting fit-gap and golden-scenario test pack.
- Indonesian tax workflows, format adapters, statutory reporting and practitioner-reviewed rules require dedicated development.
- EIL code cannot be installed wholesale; useful ideas must be audited and reimplemented/adapted carefully with license obligations respected.
- Official Coretax file formats and manual portal steps can change; registry and fixtures need active maintenance.

## Guardrails
- Never create a parallel GL or AR/AP ledger.
- Tax calculations must be reproducible and must not silently alter GL postings.
- Tax-only fields must not become mandatory on unrelated ERPNext core transactions.
- Do not claim a file is submitted/accepted without portal evidence.
- Do not hard-code rates or template structures without current official source and practitioner review.
- No production deployment or migration is authorized by this ADR.

## Verification and follow-up
- P1 clean-core CI run #24 (49913521653) passed the selected install/smoke/procure-to-pay/order-to-cash regression steps; this is not a full accounting/tax sign-off.
- P4: complete the golden accounting scenarios in FINANCE_ACCOUNTING_FIT_GAP.md.
- P5: complete official workflow/format registry, tax rule matrix, golden files and tax-to-GL reconciliation.
- Keep ROADMAP.md as the authoritative phase/status source.
