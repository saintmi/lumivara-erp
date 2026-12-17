# P4 — ERPNext ↔ Odoo Posting Boundary and Reconciliation Proof

Last updated: 2026-12-17  
Status: **Design/test specification — implementation blocked on P3 app repository and exact Odoo candidate**  
Authority: [ROADMAP.md](../ROADMAP.md) · [ARCHITECTURE.md](ARCHITECTURE.md) · [FINANCE_ACCOUNTING_FIT_GAP.md](FINANCE_ACCOUNTING_FIT_GAP.md)

## 1. Purpose

This specification prevents the most serious financial architecture failure in Lumivara: one commercial or inventory event being posted to both ERPNext and Odoo.

**Non-negotiable invariant:** Odoo is the only live GL, AR/AP, payment-allocation and bank-reconciliation system of record. ERPNext is authoritative for operational commercial documents, physical stock quantity, batch/serial identity and delivery/receipt execution. Lumivara owns the event contract, mapping, idempotency, retry/replay, correction lineage, reconciliation and exception UX.

P1 proved that ERPNext's native perpetual-inventory Purchase Receipt, Purchase Invoice, Sales Invoice and Payment Entry can create GL entries. That is useful platform evidence, but it also means those native documents cannot simply be mirrored into Odoo while their ERPNext postings remain live.

## 2. Source-of-truth matrix

| Business fact | Authority | Cross-system behavior |
|---|---|---|
| Customer, supplier, item, UOM, warehouse, batch, serial | ERPNext | Sync stable external IDs to Odoo; resolve duplicates before activation |
| Purchase Order and physical receipt | ERPNext | Odoo receives receipt event/reference and valuation facts; no second PO/receipt execution |
| Sales Order, allocation, picking and Delivery Note | ERPNext | Odoo receives delivered quantity and source lineage; no second stock issue |
| Customer invoice, supplier bill, credit/debit note | Odoo | Created in Odoo from approved ERPNext operational source references; ERPNext must not create a parallel posted invoice |
| GL, AR/AP, payment allocation and bank reconciliation | Odoo | No live ERPNext GL/AR/AP ledger |
| Physical quantity, batch/serial and stock status | ERPNext | Odoo may receive accounting valuation events, not become a competing physical stock authority |
| Tax calculation/register and statutory output | Odoo, after localization verification | Lumivara links source event, tax result, export artifact and Coretax evidence |
| Integration event, mapping, retries, reconciliation | Lumivara | Immutable event identity and audit evidence in both directions where applicable |

## 3. Candidate posting patterns — decision still open

Do not select a pattern from documentation alone. Prove it in a disposable ERPNext site and the exact Odoo candidate before ratifying an ADR.

### Pattern A — Operational-only ERPNext documents; Odoo creates invoices

- ERPNext uses Purchase Order, Purchase Receipt, Sales Order, Pick/Delivery Note and Stock Entry for operational execution.
- Odoo creates the legal/accounting customer invoice and supplier bill from approved source documents/events.
- ERPNext Sales Invoice and Purchase Invoice are not submitted as accounting documents.
- ERPNext perpetual-inventory posting must be disabled or otherwise safely suppressed for the production company if its stock documents would create a second GL. This is not yet proven.
- Odoo posts the sole AR/AP, revenue/expense, tax and inventory valuation journal entries.

### Pattern B — Dedicated non-posting operational invoice records

- Use Lumivara-owned operational billing records in ERPNext only if native invoice lifecycle cannot be safely used without GL postings.
- The record stores commercial references, delivered lines, prices/discount context and a stable source ID, but it is not a ledger invoice and must not imply tax issuance.
- Odoo remains the only place where a posted accounting/tax invoice exists.
- Avoid creating a duplicate invoice UX unless a real operational requirement justifies it.

### Pattern C — ERPNext invoice drafts as an operational handoff

- Native Sales Invoice/Purchase Invoice may be used only as an unsubmitted draft handoff if testing proves drafts do not create GL or unintended stock/AR/AP effects.
- A draft is not the legal invoice, tax invoice, receivable or payable.
- Prevent users from submitting these drafts; server-side permission/state guards are mandatory.
- This pattern is not approved until cancellation, correction, partial delivery and duplicate prevention are tested.

## 4. Inventory valuation and stock posting boundary

This is a separate critical decision from invoice ownership.

1. ERPNext must retain authoritative physical stock quantities, batch/serial provenance, warehouse and stock status.
2. Odoo must own the sole inventory asset, GRNI/accrual, COGS and other GL balances.
3. If ERPNext perpetual inventory is enabled, stock receipts/issues can create GL entries. P1 explicitly exercised this behavior. Therefore, either:
   - prove a supported ERPNext operational configuration in which stock transactions retain required stock-ledger/valuation behavior but do not post GL; or
   - implement a different, supported operational-to-accounting boundary with explicit controls. Do not patch ERPNext core or silently delete GL entries.
4. The selected design must explain where the authoritative inventory cost is calculated (FIFO/moving average and landed costs), how cost layers/adjustments reach Odoo, and how the two systems reconcile without Odoo becoming a competing physical-stock ledger.
5. For every stock event, the integration must distinguish physical quantity, valuation rate, total valuation delta, accounting date, currency, warehouse/company dimensions, batch/serial identity and source document.
6. Returns, supplier price variances, freight/import duty/landed cost, write-offs, damage, expiry, stock count and backdated transactions must have explicit valuation behavior.

### Minimum posting map to prove

| Operational event | Expected Odoo accounting effect (illustrative; policy mapping required) |
|---|---|
| Goods receipt | Debit inventory/stock-in-transit; credit GRNI/receipt accrual |
| Supplier invoice | Debit GRNI/price variance and eligible input tax; credit AP |
| Customer delivery | Debit COGS; credit inventory |
| Customer invoice | Debit AR; credit revenue and output tax |
| Customer receipt/payment | Debit bank/cash clearing; credit AR |
| Supplier payment | Debit AP; credit bank/cash |
| Customer return/credit note | Reverse or adjust revenue, output tax, AR and inventory/COGS according to approved return state |
| Supplier return/debit note | Reverse or adjust inventory/GRNI/AP and applicable tax |
| Stock adjustment/write-off | Debit/credit approved variance account against inventory |
| Landed-cost adjustment | Adjust inventory valuation and corresponding payable/accrual/clearing account |

This table is a test target, not an approved Indonesian accounting policy or final account mapping.

## 5. Integration event contract

Every event sent to Odoo must include at minimum:

- `event_id`: globally unique immutable event ID.
- `source_system`, `source_doctype`, `source_name`, `source_version` and source document status.
- `event_type`, `event_timestamp`, `accounting_date` and effective date.
- Company, branch, currency, exchange rate and relevant accounting dimensions.
- Stable customer/supplier/item/UOM/warehouse/batch/serial external IDs as relevant.
- Quantity, unit, unit cost, valuation delta, tax context and source line IDs.
- `correlation_id`, `idempotency_key`, payload schema version and payload hash.
- Correction/cancellation/return reference to the original event.
- Processing state, attempt count, last error, Odoo document IDs and reconciliation status.

**Idempotency rule:** the same `idempotency_key` and payload hash must never create a second Odoo document or journal. Same key with a different payload hash must be rejected and routed to an exception queue; it must not overwrite the original event.

**Delivery rule:** use a durable outbox and at-least-once delivery with idempotent Odoo consumption. Do not rely on a single HTTP call or an in-memory queue for financial events.

**Correction rule:** submitted financial documents are corrected through explicit reversal/credit/debit note and replacement lineage. Never mutate a posted event payload in place.

## 6. Required test matrix

| ID | Scenario | Required assertion |
|---|---|---|
| P4-POST-001 | Submit ERPNext Purchase Receipt under candidate operational configuration | Required stock ledger update; zero ERPNext GL rows |
| P4-POST-002 | Submit ERPNext Delivery Note | Required stock issue and batch/serial lineage; zero ERPNext GL rows |
| P4-POST-003 | Submit ERPNext Stock Entry (transfer/adjustment) | Correct quantity/status; no duplicate ERPNext GL |
| P4-POST-004 | Attempt to submit ERPNext Sales Invoice | Server-side block or explicitly approved non-posting behavior; no ERPNext GL/AR |
| P4-POST-005 | Attempt to submit ERPNext Purchase Invoice | Server-side block or explicitly approved non-posting behavior; no ERPNext GL/AP |
| P4-POST-006 | Create Odoo customer invoice from delivered ERPNext lines | Exactly one Odoo posted invoice; correct revenue, tax and AR |
| P4-POST-007 | Create Odoo supplier bill from receipt/invoice reference | Exactly one Odoo posted bill; correct GRNI, tax and AP |
| P4-POST-008 | Retry identical event 10 times | Exactly one Odoo document/posting |
| P4-POST-009 | Same idempotency key, changed payload | Hard reject, immutable original and visible exception |
| P4-POST-010 | Timeout after Odoo commit, before ERPNext acknowledgement | Retry discovers prior Odoo result; no duplicate posting |
| P4-POST-011 | Out-of-order receipt and supplier invoice | Pending dependency or controlled accrual; no silent misposting |
| P4-POST-012 | Partial receipt and partial supplier bill | Correct remaining quantity and GRNI balance |
| P4-POST-013 | Partial delivery and partial customer invoice | Correct delivered/invoiced quantities and revenue/AR |
| P4-POST-014 | Customer return and credit note | Correct stock, revenue, tax and AR reversal lineage |
| P4-POST-015 | Supplier return and debit note | Correct stock, GRNI/AP and tax reversal lineage |
| P4-POST-016 | Landed cost and later cost adjustment | Valuation delta and Odoo inventory balance reconcile |
| P4-POST-017 | Backdated event in closed Odoo period | Rejected or routed through approved reopen/adjustment workflow |
| P4-POST-018 | Duplicate external source document | Uniqueness guard prevents a second invoice or journal |
| P4-POST-019 | Cancel/reverse source event after successful posting | Controlled reversal with linked original and audit history |
| P4-POST-020 | Reconciliation by source document, period and account | Zero unexplained variance; every difference has owner/status |
| P4-POST-021 | Odoo unavailable for an extended period | Durable queue, bounded retries, alerting and safe replay |
| P4-POST-022 | Branch/company/currency mismatch | Server-side rejection before posting |
| P4-POST-023 | Permission and segregation-of-duties matrix | Unauthorized users cannot post, override, replay or reconcile-close |
| P4-POST-024 | Tax export from Odoo invoice | Correct tax snapshot and official-format evidence; no second ERPNext tax posting |

## 7. Reconciliation and operational controls

Required reconciliation dimensions:

- ERPNext source document/line ↔ Lumivara event ↔ Odoo document/line.
- ERPNext physical stock quantity and valuation delta ↔ Odoo inventory asset movement.
- Delivered quantity ↔ invoiced quantity, with explicit partial/backorder/return states.
- GRNI ↔ received-but-not-invoiced purchase receipts.
- AR/AP subledgers ↔ GL control accounts.
- Tax register ↔ Odoo tax accounts ↔ official Coretax export/portal evidence.
- Daily/period totals by company, branch, warehouse, currency and account.

Every reconciliation difference must show source IDs, amounts, timestamps, reason, owner, retry/adjustment status and closure evidence. “Sync successful” is not equivalent to “reconciled”.

## 8. Blocking decisions and evidence required

| Decision | Current status | Must be proven by |
|---|---|---|
| Can ERPNext operational stock transactions run without live GL while preserving required stock behavior? | OPEN / BLOCKING | Disposable ERPNext integration test on exact pinned version |
| Should operational invoice records be native drafts or Lumivara custom DocTypes? | OPEN | Working prototype, permission tests and owner workflow trial |
| Which system calculates authoritative inventory cost layers and landed cost? | OPEN / BLOCKING | Finance policy decision and cross-system valuation golden cases |
| Which Odoo edition/version provides required GL, AR/AP, bank reconciliation and statutory reporting? | OPEN / BLOCKING | Clean install, module/license inventory and accountant/practitioner review |
| How are corrections/reversals and closed-period events handled? | OPEN | Golden test pack and approved finance policy |
| What are account mappings, dimensions and tax rules? | POLICY DECISION NEEDED | Finance/tax owner and practitioner-approved mapping |

Safety-critical accounting behavior stays disabled until the relevant decision is resolved. Do not enable production posting based on a mock API, a successful HTTP response, or a balanced sample journal alone.

## 9. Exit criteria

P4 posting-boundary design can pass only when:

1. A tested supported pattern is recorded in an ADR.
2. ERPNext stock transactions create no duplicate live GL under the selected configuration.
3. ERPNext invoice posting is prevented or otherwise proven non-posting.
4. Odoo creates the sole invoices, payments and GL postings.
5. All 24 scenarios pass on disposable integrated environments with synthetic data.
6. Idempotency, retry, replay, cancellation and correction lineage are demonstrated.
7. Stock valuation, GRNI, COGS, AR/AP, tax and GL reconcile with zero unexplained variance.
8. Finance owner/practitioner signs off policy-dependent mappings.
9. No production deployment or migration is implied by P4 technical PASS.
