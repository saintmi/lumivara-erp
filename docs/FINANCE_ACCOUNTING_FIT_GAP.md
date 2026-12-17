# Lumivara Finance & Accounting Fit-Gap

Last updated: 2026-12-17  
Status: **Design and verification plan — not a claim of production accounting readiness**  
Authority: [ROADMAP.md](../ROADMAP.md) · [ARCHITECTURE.md](ARCHITECTURE.md)  
Related: [ERPNext Fit-Gap](ERPNext_FIT_GAP.md) · [Indonesia Tax File Workflow](INDONESIA_TAX_FILE_WORKFLOW.md)

## 1. Decision and scope

ERPNext native Accounting is the single accounting engine and General Ledger system of record. Lumivara will not deploy Odoo as a second ERP/accounting platform and will not create a parallel AR/AP or GL.

The purpose of this document is to distinguish:
- Capabilities already present in ERPNext and to be configured.
- Indonesian accounting policies that require setup and practitioner approval.
- Lumivara-specific workflow, controls, reports and UX that require custom extensions.
- Unverified accounting/tax scenarios that must remain blocked from production until tested.

This is a fit-gap and test plan, not an assertion that every Indonesian statutory accounting or tax requirement is already satisfied by ERPNext.

## 2. Ownership model

| Domain | System of record | Lumivara responsibility |
|---|---|---|
| Customer/supplier/item and commercial source documents | ERPNext | Configure master data, optional tax profiles and validation |
| Sales/purchase invoices and credit/debit notes | ERPNext | Configure workflow, account/tax templates and audit controls |
| General Ledger and journal entries | ERPNext native Accounts | Preserve native posting engine; add policy configuration and reports only |
| AR/AP and payment allocation | ERPNext native Accounts | Aging, collection/payable queues, controls and reconciliation |
| Bank/cash and bank reconciliation | ERPNext native Accounts | Bank-specific import mappings and exception UX |
| Stock valuation and landed cost | ERPNext Stock/Accounts | Validate accounting integration and close reconciliation |
| Fixed assets/depreciation | ERPNext Assets/Accounts | Asset categories, useful-life/depreciation policy and reports |
| Indonesian tax calculation/register | Lumivara Finance & Tax extension | Effective-dated rules, tax snapshots, tax registers, validation and reconciliation |
| Coretax exchange | Lumivara file adapters + authorized human operator | Format registry, XML/XLSX validation, export evidence, result import and manual handoff |

No second ledger is permitted. Any cached dashboard values must be read-only, traceable to ERPNext and reconciled.

## 3. Native capability baseline to verify

ERPNext provides candidate native capabilities for:
- Chart of Accounts, double-entry GL and GL Entry.
- Sales Invoice, Purchase Invoice and tax/charge templates.
- AR/AP, party ledgers, aging and payment allocation.
- Payment Entry, advances, bank accounts and bank reconciliation.
- Journal Entry and Period Closing Voucher.
- Fixed Asset, depreciation schedule and asset repair.
- Cost Center, Accounting Dimension, Project and Budget.
- Stock valuation, landed cost and stock/accounting integration.
- Financial statements and report templates.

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
- Chart of Accounts and accounting policy are reviewed by the finance owner/practitioner.
- Golden scenarios ACC-001 through ACC-020 have automated or reproducible test evidence.
- Every GL voucher balances and source documents trace through to GL entries.
- AR/AP aging reconciles to party ledgers and control accounts.
- Stock valuation reconciles to inventory GL accounts.
- Bank reconciliation handles matched, unmatched, duplicate and reversal cases.
- Tax registers reconcile to GL accounts with differences explained.
- Branch, cost center and project dimensions are consistent.
- Permissions, cancellation/amendment and period-close controls pass.
- Financial statements and management reports are reviewed against expected examples.

## 8. Explicit non-goals

- Building a new double-entry accounting engine.
- Deploying Odoo or another ERP as a parallel ledger.
- Duplicating AR/AP subledgers.
- Treating generic ERPNext tax withholding configuration as proof of Indonesian tax compliance.
- Hard-coding tax rates or accounting policy without effective dates and authoritative review.
- Production financial/tax sign-off based only on CI installation success.


## 9. P1 evidence boundary

The 1,132 passing upstream tests are platform regression evidence, not a substitute for Lumivara's own golden scenarios. In particular, run #24 does not prove the correctness of Lumivara's chart of accounts, branch accounting policy, tax mapping, official Coretax output, tax period close, all landed-cost allocation choices, all stock valuation methods, or production migration/restore. Keep these as explicit P4/P5/P7 gates.
