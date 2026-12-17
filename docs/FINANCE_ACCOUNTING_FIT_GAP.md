# Lumivara Finance & Accounting Fit-Gap

Last updated: 2026-12-17  
Status: **Design and verification plan — not a claim of production accounting readiness**  
Authority: [ROADMAP.md](../ROADMAP.md) · [ARCHITECTURE.md](ARCHITECTURE.md)  
Related: [ERPNext Fit-Gap](ERPNext_FIT_GAP.md) · [Indonesia Tax File Workflow](INDONESIA_TAX_FILE_WORKFLOW.md)

## 1. Decision and scope

Odoo is the selected sole accounting engine and General Ledger/AR/AP system of record. ERPNext remains the operational ERP and source of commercial/inventory events. No parallel live GL or AR/AP ledger is permitted.

The purpose of this document is to distinguish:
- Odoo accounting capabilities and Indonesian localization that must be verified and configured.
- Operational source documents/events in ERPNext that must map to Odoo accounting records.
- Lumivara-specific integration, controls, reports, reconciliation and UX that require custom extensions.
- Unverified accounting/tax scenarios that must remain blocked from production until tested.

This is a fit-gap and test plan, not an assertion that every Indonesian statutory accounting or tax requirement is already satisfied by ERPNext.

## 2. Ownership model

| Domain | System of record | Lumivara responsibility |
|---|---|---|
| Customer/supplier/item and commercial source documents | ERPNext | Configure master data, optional tax profiles and validation |
| Sales/purchase invoices and credit/debit notes | ERPNext | Configure workflow, account/tax templates and audit controls |
| General Ledger and journal entries | Odoo Accounting | Sole GL; posting rules, journals, periods and audit controls |
| AR/AP and payment allocation | Odoo Accounting | Sole party ledgers, aging, collections/payables and allocation |
| Bank/cash and bank reconciliation | Odoo Accounting | Bank import, matching, exceptions and reconciliation |
| Operational stock quantity/batch/serial | ERPNext Stock | Operational stock source; accounting valuation feed to Odoo must be defined and reconciled |
| Stock valuation and landed cost accounting | Odoo Accounting, fed by ERPNext operational events | One valuation/posting policy; no duplicate ERPNext live GL |
| Fixed assets/depreciation | Odoo Accounting | Asset categories, useful-life/depreciation policy and reports |
| Indonesian tax calculation/register | Odoo Accounting + verified Indonesian localization | Tax rules, tax records, statutory reporting and reconciliation; verify actual coverage |
| Coretax exchange | Odoo-supported workflow or controlled Lumivara adapter + authorized human operator | Exact workflow format, validation, export evidence and manual portal handoff |

Odoo is the only live ledger. ERPNext operational documents and stock events feed Odoo through idempotent integration; all cross-system balances and posting batches must reconcile. ERPNext GL must not be used as a second production ledger.

## 3. Native capability baseline to verify

Odoo provides candidate accounting capabilities to verify for:
- Chart of Accounts, double-entry GL, journals and period controls.
- Customer/vendor invoices, credit notes, payment matching and party ledgers.
- AR/AP aging, advances, bank accounts and reconciliation.
- Fixed assets, depreciation, analytic dimensions and budgets.
- Financial statements, tax reports and statutory outputs supported by selected localization.
- Stock valuation/landed-cost accounting only if fed from ERPNext through an explicitly reconciled integration design.

P1 run #24 (49913521653) verifies a clean ERPNext installation and nine upstream regression modules: Purchase Order 114, Purchase Receipt 246, Batch 38, Serial No 13, Sales Order 153, Delivery Note 165, Purchase Invoice 140, Sales Invoice 177 and Payment Entry 86 — **1,132 tests passed**. This is strong upstream regression evidence for common accounting-producing transaction paths, but it does **not** fully validate Lumivara's Indonesian accounting policy scenarios below. The detailed accounting acceptance gate belongs to P4.

## 4. Indonesian distribution accounting policy decisions

These are policy questions to resolve with the finance owner/practitioner before configuration; do not hard-code assumptions:

1. Chart of Accounts: company legal structure, PSAK presentation, account numbering, branch and business-line dimensions.
2. Revenue recognition: timing for delivery, customer acceptance, installation/commissioning, service contracts and partial delivery.
3. Purchase recognition: receipt versus supplier invoice, invoice price variance and goods-in-transit treatment.
4. Inventory valuation: FIFO or moving average per item/company policy; landed costs, freight, insurance, import duties and allocation.
5. Sales discounts and rebates: line/header discount allocation, promotional discounts, retrospective rebates and approval.
6. Returns and credit notes: inventory restocking/quarantine, revenue reversal, tax adjustment and cost reversal.
7. Customer deposits/advances: receipt, allocation, refund and unapplied balances.
8. Supplier advances: payment, allocation, exchange differences and refund.
9. Multi-currency: exchange-rate source, rate date, realized/unrealized gain/loss and import purchase valuation.
10. Fixed assets: capitalization threshold, useful life, depreciation method, componentization, impairment and disposal.
11. Branches: accounting dimensions, branch-level profit/loss and NITKU linkage without duplicating the ledger.
12. Period close: cut-off, accruals, prepayments, stock valuation, tax reconciliation, approval and reopening policy.
13. Withholding: payer/recipient roles, timing, tax basis, payable/receivable accounts and evidence references.
14. Tax versus accounting dates: distinguish invoice date, posting date, delivery/acceptance date, tax event date and tax period.
15. Related-party/intercompany transactions: only if multi-company is confirmed; do not overbuild without actual requirement.

## 5. Golden accounting scenarios

Each scenario must assert source document state, GL entries, party balances, stock ledger/value, tax register effects, dimensions and audit trail.

| ID | Scenario | Required assertions |
|---|---|---|
| ACC-001 | Domestic taxable sale, one item | Receivable, revenue, output tax and stock/COGS postings balance |
| ACC-002 | Sale with multiple lines and mixed tax treatment | Correct line classification, tax accounts and totals |
| ACC-003 | Header and line discounts | Deterministic discount allocation, revenue/tax base and rounding |
| ACC-004 | Partial delivery and partial invoice | Correct quantities, revenue/inventory timing and remaining order state |
| ACC-005 | Customer return and credit note | Stock disposition, revenue/COGS reversal, receivable and tax adjustment |
| ACC-006 | Purchase receipt then supplier invoice | Receipt accrual/stock and invoice clearing/variance behavior |
| ACC-007 | Purchase with freight/insurance/landed cost | Correct allocation to inventory/cost and GL reconciliation |
| ACC-008 | Supplier return/debit note | Inventory, payable, tax and valuation reversal |
| ACC-009 | Customer advance then invoice allocation | Liability/advance clearing and residual receivable |
| ACC-010 | Supplier advance then purchase allocation | Advance clearing and residual payable |
| ACC-011 | Bank receipt/payment and reconciliation | Bank, AR/AP, fees, dates and unmatched exceptions |
| ACC-012 | Multi-currency purchase/payment | Rate source/date, realized difference and valuation |
| ACC-013 | Fixed asset acquisition and depreciation | Capitalization, depreciation, disposal and GL |
| ACC-014 | Stock adjustment, expiry write-off and quarantine | Stock valuation, expense account, approval and audit |
| ACC-015 | Multiple branches/cost centers | Balanced company GL with correct dimensions and branch reports |
| ACC-016 | PPh withholding as payer | Withholding basis, payable, supplier settlement and tax register |
| ACC-017 | PPh withholding as recipient | Receivable/credit treatment and evidence link |
| ACC-018 | Period close and reopen under approval | Closing balances, blocked edits, audit and controlled reopen |
| ACC-019 | Tax date differs from accounting date | Separate tax period/register and GL posting behavior |
| ACC-020 | Tax-to-GL reconciliation | Tax registers reconcile to mapped GL accounts with explainable differences |

## 6. Required Lumivara extensions (only after native fit-gap)

Potential extensions, subject to prototype and implementation review:
- Finance workspace with role-specific queues for collections, payables, bank exceptions and period close.
- Accounting Policy Profile with effective dates and approval.
- Branch/business-line dimensions presets and validation.
- Tax Profile and Tax Rule Version linked to native ERPNext documents.
- Tax Calculation Snapshot and Tax Register Entry.
- Tax-to-GL reconciliation report and exception case.
- Period-close checklist and evidence package.
- Drill-through from financial statements to GL and source documents.

Do not replace native ERPNext Account, GL Entry, Sales Invoice, Purchase Invoice, Payment Entry or Bank Transaction with custom equivalents.

## 7. Acceptance gates

P4 cannot pass until:
- Odoo edition/version and required accounting/localization modules are selected with license/security review.
- Chart of Accounts and accounting policy are reviewed by the finance owner/practitioner.
- ERPNext operational invoice/stock events map to Odoo without duplicate GL postings; retries, corrections, cancellations and replay are idempotent.
- Golden scenarios ACC-001 through ACC-020 have automated or reproducible test evidence.
- Every GL voucher balances and source documents trace through to GL entries.
- AR/AP aging reconciles to party ledgers and control accounts.
- Stock valuation reconciles to inventory GL accounts.
- Bank reconciliation handles matched, unmatched, duplicate and reversal cases.
- Odoo tax registers reconcile to Odoo GL accounts with differences explained.
- Branch, cost center and project dimensions are consistent.
- Permissions, cancellation/amendment and period-close controls pass.
- Financial statements and management reports are reviewed against expected examples.

## 8. Explicit non-goals

- Building a new double-entry accounting engine.
- Running ERPNext and Odoo as parallel live ledgers.
- Duplicating AR/AP subledgers.
- Treating generic ERPNext tax withholding configuration as proof of Indonesian tax compliance.
- Hard-coding tax rates or accounting policy without effective dates and authoritative review.
- Production financial/tax sign-off based only on CI installation success.


## 9. P1 evidence boundary

The 1,132 passing upstream ERPNext tests are operational-platform regression evidence, not accounting acceptance for the Odoo design. They do not prove ERPNext-to-Odoo integration, Odoo localization, chart of accounts, tax mapping, official Coretax output, stock valuation transfer, tax-period close or production migration/restore. Keep these as explicit P4/P5/P7 gates.
