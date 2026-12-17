# P2 Evidence-to-Workflow Matrix

Date: 2026-12-17  
Status: **Design/build reference; final business acceptance deferred until application-ready administrator trial**  
Authority: [ROADMAP.md](../ROADMAP.md) · [P2_WORKFLOW_SPECIFICATION.md](P2_WORKFLOW_SPECIFICATION.md) · [P2 Business Acceptance Pack](P2_BUSINESS_ACCEPTANCE.md) · [SCREEN_INVENTORY.md](SCREEN_INVENTORY.md)

## 1. Evidence handling rules

- **Screenshot-observed:** directly visible in the seven owner-provided Digikes Apotek THT screenshots. Cite only the screen patterns actually captured.
- **Administrator-informed:** first-hand operational knowledge from the owner's administrator, who directly uses Digikes. This is valid primary research, but do not attribute a specific rule to the administrator unless it has actually been stated or recorded.
- **Lumivara proposal:** an intentional product design, not an approved business policy merely because it appears in a prototype or specification.
- **Unverified:** a specific workflow rule, regulatory interpretation, role restriction or platform behavior not yet substantiated. Assign an owner and resolution phase; do not turn uncertainty into invented policy.
- **Final Lumivara acceptance:** only after the application is ready for practical use and the administrator executes the workflow in a safe trial environment. Screenshot review, recollection and synthetic prototype checks are not UAT sign-off.

The seven existing screenshots remain valid primary evidence. Do not request them again and do not require a new Digikes Supplier/PBF account as a blanket prerequisite.

## 2. Six-workflow evidence matrix

| Lumivara workflow | Existing screenshot evidence | Administrator knowledge as research input | Specific gaps to manage during build | Lumivara design / safe implementation direction | Final administrator trial |
|---|---|---|---|---|---|
| **A. Goods receipt / GRN** | DG-U05 shows purchase-invoice entry with supplier, PO reference, tax type, receiving warehouse, item lines, expiry/batch-related fields, discounts/charges, notes and invoice upload/read action. This is direct evidence of the captured purchase-entry UI, not proof that physical receipt and supplier invoice are the same transaction. | Admin may explain the actual purchase-entry sequence, what the expiry/batch fields mean in daily use, who enters them and how invoice upload is used. Record only details actually supplied. | Whether receipt, QC, quarantine/release and supplier invoice are separate steps; mandatory lot/expiry rules; over/short/damaged receipt; serial capture; approval and accounting boundary. | Keep physical receipt separate from quality release and supplier invoice where required. Capture lot/expiry/serial at receipt; block saleable availability until permitted release. Use native ERPNext stock documents and explicit QC/hold records. | Create PO, receive partial/full quantities, record batch/expiry/serial, process discrepancy/hold, release eligible stock and verify stock ledger plus audit trail. |
| **B. Sales Order / Surat Pesanan** | DG-U04 shows cashier/sales console patterns: searchable items, cart/line grid, running total, discount modes, promotions/charges, summary panel and fixed action bar. It does not directly show distributor SP qualification/credit logic. | Admin may describe actual order-entry, pricing, discount and cashier practices they personally use/administer. | PBF customer qualification/licence, credit exposure, price tiers, SP approval, backorder/partial delivery and requested shelf-life rules. | Native Sales Order remains operational source. Purpose-built entry console may improve speed, but server-side qualification, credit and pricing controls must be explicit, permissioned and auditable. Do not activate unconfirmed legal/credit rules by guess. | Enter a representative SP/order, test pricing/discount, permitted and blocked customer states, approval path, partial fulfilment and linked downstream documents. |
| **C. FEFO picking** | DG-U05 exposes expiry/batch-related fields in purchase entry; DG-U03 shows product/SKU/rack list patterns. Neither screenshot proves distributor FEFO allocation, quarantine or recall enforcement. | Admin may explain how expiry and batch data are currently maintained and how staff select stock, if within their direct operating knowledge. | Distributor FEFO policy, minimum remaining shelf life by customer, blocked stock categories, reservation interaction, override permissions, recall and audit requirements. | Use native batch/stock identity and server-authoritative allocation. Suggest earliest eligible expiry; exclude expired/held/recalled/damaged stock; any override requires explicit permission, reason and audit record. Keep custom enforcement behind tests. | Pick an order with multiple lots, prove eligible FEFO ordering, block expired/held stock, test insufficient eligible quantity and authorized override with audit evidence. |
| **D. AR / collection / TTF** | DG-U04 shows sales totals, discounts and charges; it does not show distributor receivables aging, collection assignment, TTF or payment allocation. | Admin may describe payment collection, proof/document handling and follow-up routines only where they have first-hand knowledge. | Distributor AR aging, collector role, TTF fields/statuses, short-pay/dispute handling, bank matching, credit notes and Odoo posting/allocation behavior. | Odoo owns AR/AP, payment allocation and GL. Lumivara provides operational collection follow-up, evidence and cross-system references. Never show a payment as posted merely because a collection note or sync event exists. | Review customer aging, record collection evidence, allocate a receipt in Odoo, test partial/short payment and reconcile invoice, receipt and GL references. |
| **E. Tax document queue / Coretax** | DG-U05 shows a tax-type field and PKP status in the purchase-entry UI. It does not establish tax calculation correctness, official export schema or Coretax submission. | Admin may explain current tax data entry and document handling where known; tax interpretations require the authorized tax practitioner. | Effective tax rules, DPP/discount/rounding, NPWP/NIK/NITKU requirements by workflow, official XML/Excel template revisions, corrections and portal rejection handling. | Odoo is selected accounting/tax platform and sole GL/AR/AP. Lumivara tracks source linkage, validation, file preparation and evidence. Coretax portal steps remain manual unless an official supported integration is independently verified. Never claim submitted/accepted without portal evidence. | Prepare a representative tax period/file, validate source totals and identities, export the prescribed format, perform authorized manual portal action and reconcile returned status evidence. |
| **F. Equipment 360** | DG-U03 shows product/SKU/rack master-list patterns. The seven captures do not show serial-to-customer installation, warranty, calibration or service history. | Admin may describe equipment master-data and after-sales practices if personally used or administered. | Serial traceability, customer/site transfer, installation/commissioning, warranty entitlement, PM/calibration, service contract, principal RMA and technician qualifications. | Native Serial No and stock documents remain identity foundation. Lumivara adds linked installation, warranty, maintenance, calibration and service timeline; do not mark installed/commissioned without required evidence. | Receive and deliver a serialized device, install/commission at a site, register warranty, create service/PM/calibration events and verify complete serial history. |

## 3. Cross-workflow implementation controls

1. Every rule in code/config must have an evidence class, owner and source reference.
2. A UI field or prototype status is not proof of a business rule or persisted backend behavior.
3. Safety-critical and legally material unknowns block activation of the affected workflow until resolved; do not bypass them with silent defaults.
4. Non-critical unknowns may be implemented as configurable proposals only when the owner approves the assumption and the UI makes the behavior explicit.
5. ERPNext remains authoritative for commercial and inventory execution; Odoo remains authoritative for accounting, AR/AP, GL and tax. Integration must be idempotent, replay-safe and reconciled.
6. Coretax file creation is not portal submission or acceptance.
7. Preserve actor, timestamp, before/after values, reason and linked source documents for approvals, overrides and status transitions.

## 4. Application-ready trial gate

The administrator trial may start only when:

- the six workflows are implemented in the real application, not only in a synthetic prototype;
- the trial environment is isolated from production and contains realistic, non-sensitive test data;
- role/permission checks and server-side validations are exercised;
- ERPNext stock/commercial persistence and Odoo accounting/tax integration are tested where in scope;
- known defects and unverified assumptions are visible in a trial register;
- each scenario has expected results and evidence capture instructions.

For each workflow, record **Accept**, **Accept with conditions**, or **Reject**, the actor/role, test data reference, steps, expected/actual result, evidence, defects, owner and retest. P2 business acceptance remains open until all six outcomes and all critical conditions are resolved or explicitly deferred with owner approval.

## 5. Explicit non-goals

- No request to resend or recreate the seven existing screenshots.
- No preliminary administrator interview or screenshot walkthrough as a release gate.
- No blanket requirement for a new Digikes Supplier/PBF account.
- No claim that the administrator has already validated Lumivara workflows.
- No production deployment, production migration or destructive data action is authorized by this matrix.
