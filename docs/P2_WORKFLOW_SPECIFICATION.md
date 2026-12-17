# P2 — Six Core Workflow Specification

- Status: **Design baseline complete; all business rules marked as observed, proposed or unverified**
- Date: 2026-12-17
- Prototype: [prototypes/p2/index.html](../prototypes/p2/index.html)
- UX evidence: [SCREEN_INVENTORY.md](SCREEN_INVENTORY.md)
- Architecture: [ADR-001](ADR-001-HYBRID-DESK-FIRST.md)

## Evidence labels

- **[U] Observed:** directly visible in the seven owner-provided Apotek THT screenshots; not evidence of Supplier/PBF semantics.
- **[D] Documented:** supported by official platform/product documentation.
- **[I] Inferred proposal:** proposed Lumivara interaction or field pending owner/process-user confirmation.
- **[V] Unverified:** requires a specific policy decision, practitioner review or additional evidence. It does not automatically require Supplier/PBF trial access; administrator first-hand knowledge may inform the design, while final Lumivara acceptance is deferred to application-ready trial.

## Workflow specification

### 1. Goods receipt / GRN

- Primary actors [I/V]: purchasing, warehouse receiver, quality inspector, finance/AP.
- Entry [I]: from submitted PO or approved return/transfer reference.
- Header [I]: PO, supplier, receiving warehouse, physical receipt date/time, delivery note, receiving actor.
- Lines [I]: item, ordered qty, received qty, rejected qty, UOM, batch/lot, expiry date, serial numbers, supplier batch reference, storage/bin.
- Validations [I/V]: PO open/residual qty; item/UOM consistency; mandatory batch/serial policy per item; expiry not in past; duplicate serial rejection; quantity variance reason; required supplier documents; QC result before release.
- Proposed states [I]: Draft → Receiving → Inspection → Accepted / Partial / Quality Hold → Released; Rejected/Cancelled with reason.
- Exceptions [V]: over/short receipt, damaged goods, missing/illegible lot label, missing certificate, expiry below customer shelf-life requirement, non-PO receipt.
- Output [I]: native Purchase Receipt plus linked QC/hold evidence; stock availability changes only on permitted submit/release path.
- Native/custom boundary: native Purchase Receipt/Stock Ledger; custom receiving/QC console only if it preserves native server validation.
- Safety note: UI must never equate physical arrival with saleable stock.

### 2. Sales Order / Surat Pesanan

- Primary actors [I/V]: sales, sales supervisor, finance credit approver, warehouse.
- Entry [I]: customer PO/SP, quotation, repeat order or manually entered request.
- Header [I]: customer/site, SP reference/date, requested delivery, ship-to, payment terms, price list, currency, branch.
- Lines [I]: item, UOM, qty, price, discount, requested lot/expiry constraints, delivery schedule.
- Validations [I/V]: customer active and authorized; required license/qualification current; credit exposure and overdue policy; price floor/discount approval; item availability; customer-specific shelf-life requirement; tax profile completeness.
- Proposed states [I]: Draft → Validation → Approval Required / Credit Hold / Qualification Hold → Approved → Allocating → Partially Fulfilled / Fulfilled → Closed; Rejected/Cancelled with reason.
- Exceptions [V]: customer document expired, credit limit exceeded, price override, backorder, partial fulfilment, substituted item, requested expiry not satisfiable.
- Output [I]: native Sales Order with approval evidence and downstream Delivery Note linkage.
- Native/custom boundary: native Sales Order and workflow; custom fast-entry console only for line entry and validation presentation.

### 3. FEFO picking

- Primary actors [I/V]: warehouse picker, warehouse supervisor, quality/QA.
- Entry [I]: approved Sales Order / Pick List / Delivery Note demand.
- Required data [I]: item, warehouse/bin, batch, expiry, on-hand, reserved, picked, quality status, customer shelf-life minimum, requested qty.
- Validations [I/V]: exclude expired, quality-hold, quarantined, recalled, damaged and otherwise blocked stock; exclude reserved quantity; apply customer minimum remaining shelf life; order eligible batches by earliest expiry; preserve traceability; enforce role/reason for any override.
- Proposed states [I]: Ready → Suggested → Picking → Partially Picked / Picked → Reconciled; Blocked/Exception with reason.
- Exceptions [V]: insufficient eligible quantity, short shelf-life, no batch metadata, mixed UOM, damaged barcode, authorized override.
- Output [I]: native Pick List / Delivery Note stock movement with batch allocation evidence.
- Native/custom boundary: native serial/batch bundle and stock ledger; custom console for eligibility explanation and scan-first picking. Server-side allocation must be authoritative.
- Explicit boundary: P1 currently proves native expiry rejection and native expiry-order behavior only. Custom quarantine/recall/role-controlled override enforcement is P3.

### 4. Receivable / collection / TTF

- Primary actors [I/V]: AR accountant, collector, finance supervisor.
- Entry [I]: submitted Sales Invoice, customer statement, receipt or collection assignment.
- Header [I]: customer, invoice, due date, original amount, outstanding, branch, collector, TTF/document status.
- Actions [I]: filter aging, record follow-up, attach proof, register receipt, allocate payment, flag dispute/mismatch.
- Validations [I/V]: allocation cannot exceed unapplied receipt or invoice balance; party/company/currency consistency; duplicate bank/reference detection; approved write-off/discount; evidence required for disputed or short-paid item.
- Proposed states [I]: Open → Due → Overdue → Follow-up → Promise to Pay / Disputed → Partially Paid / Paid; TTF Pending / Received / Rejected tracked separately.
- Exceptions [V]: short payment, unidentified transfer, deduction, dispute, returned cheque, TTF mismatch, credit note pending.
- Output [I]: Odoo receivable/payment allocation and reconciliation references, plus auditable collection note; operational receipt evidence is linked back to ERPNext where applicable.
- Native/custom boundary: Odoo owns AR/AP, payments and GL; ERPNext remains operational source. The P2 prototype is synthetic and does not imply integration.

### 5. Tax document queue

- Primary actors [I/V]: tax preparer, reviewer, finance approver.
- Entry [I]: posted Sales Invoice / Purchase Invoice / withholding transaction by tax period.
- Header [I]: company/branch, counterparty tax identity, tax period, source voucher, workflow type, official template/schema revision.
- Validations [I/V]: required NPWP/NIK/NITKU and branch identity by workflow; item/service classification; tax code/rate effective date; DPP/discount/rounding; duplicate document; source invoice balance; required official columns/headers/data types.
- Proposed states [I]: Not Ready → Validation Error / Ready → Prepared → Reviewed → Exported → Manually Imported → Accepted / Rejected / Corrected. External states require evidence.
- Exceptions [V]: missing identity, mismatched tax base, invalid template version, correction/replacement, partial workbook failure, official portal rejection.
- Output [I]: versioned XML/XLSX or official workflow file, validation report, source links, hash, actor/time and review evidence.
- Native/custom boundary: Odoo owns tax calculation/register and supported statutory export; Lumivara integration maps ERPNext source documents into Odoo. Coretax final portal steps remain manual unless a supported official method is verified. No API or automated acceptance claim.

### 6. Equipment 360

- Primary actors [I/V]: service coordinator, field technician, sales, customer support, finance.
- Entry [I]: serial-tracked device receipt, delivery, installation, commissioning or service case.
- Identity [I]: item/model, serial, batch if relevant, principal, customer/site, delivery and installation dates.
- Lifecycle [I]: receipt → dispatch → installation → commissioning/handover → warranty → PM/calibration → repair/service → retirement/return.
- Validations [I/V]: unique serial; serial/customer/site consistency; warranty entitlement; PM/calibration due; technician qualification; required commissioning and certificate attachments.
- Proposed states [I]: In Stock → Delivered → Installed → Active → Service Due / Under Service → Returned / Retired.
- Exceptions [V]: serial mismatch, site transfer, warranty dispute, failed commissioning, overdue calibration, principal RMA.
- Output [I]: linked native Serial No and service/maintenance records, installation acceptance and certificates.
- Native/custom boundary: native Serial No and stock documents; custom read-oriented Equipment 360 timeline and service work console.

## Cross-workflow canonical rules

1. ERPNext operational documents remain authoritative for inventory and commercial execution; Odoo is authoritative for receivables, payables, payments and GL.
2. A draft, physical receipt, prepared export or UI toast is not equivalent to a submitted/posted/accepted transaction.
3. Every blocked transition must show the cause and next permitted action.
4. Overrides require role authorization, reason, actor, timestamp and before/after evidence.
5. Batch and serial identity must be preserved from receipt through transfer, delivery, return and recall.
6. Statuses shown in the prototype are illustrative until mapped to native DocTypes and approved workflows.
7. No AI/OCR auto-submit; extracted values remain a human-reviewed draft.
9. ERPNext↔Odoo sync must be idempotent and auditable; never infer success from a queued event, and reconcile source references to Odoo vouchers.
8. No custom tax rate, legal interpretation or official template is inferred from demo values.

## Final business acceptance — application-ready trial

Use [P2 Business Acceptance Pack](P2_BUSINESS_ACCEPTANCE.md) when the six workflows are implemented and usable in a safe trial environment. The administrator must execute real tasks in Lumivara; screenshots, design review and synthetic prototype tests are not final acceptance.

## Benchmark references

- Frappe Desk documents native Workspace, Awesomebar, List/Form, Report Builder, filters, pagination and document timeline: https://docs.frappe.io/framework/user/en/desk
- Odoo lot/serial documentation describes batch versus individual serial traceability across receipt, storage, delivery and recall: https://www.odoo.com/documentation/19.0/applications/inventory_and_mrp/inventory/management/lots_serial_numbers.html
- Odoo barcode documentation supports operation-specific mandatory scanning with optional manual fallback for damaged/unreadable labels: https://www.odoo.com/documentation/19.0/applications/inventory_and_mrp/barcode/setup/serial_numbers_lots.html
- Odoo expiry documentation requires lot/serial identity and expiry data at receipt before validation: https://www.odoo.com/documentation/19.0/applications/inventory_and_mrp/inventory/product_tracking/expiration_dates.html

These are design references only. They do not prove Lumivara policy, Digikes Supplier/PBF behavior, or the exact ERPNext v16 implementation.
