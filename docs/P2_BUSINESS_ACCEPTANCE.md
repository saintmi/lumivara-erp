# P2 Business Acceptance Pack — Six Lumivara Workflows

Date: 2026-12-17  
Status: **READY FOR OWNER / PROCESS-USER WALKTHROUGH — NOT YET ACCEPTED**  
Authority: [ROADMAP.md](../ROADMAP.md), P2; [P2_WORKFLOW_SPECIFICATION.md](P2_WORKFLOW_SPECIFICATION.md); [ADR-001](ADR-001-HYBRID-DESK-FIRST.md)

## 1. Purpose and decision boundary

This pack turns the P2 business gate into a short, evidence-led walkthrough. It is not a request to build more features and it does not convert synthetic prototype behavior into approved policy.

P2 has two distinct outcomes:
- **Technical baseline: PASS** — static validation and Chromium interaction run #11 passed.
- **Business acceptance: OPEN** — the process owner and representative users must validate the proposed fields, roles, exceptions, statuses, outputs and workflow order.

A reviewer may mark each scenario **Accept**, **Accept with conditions**, or **Reject**. Every non-accepted item must have an owner and disposition. Do not mark a scenario accepted solely because the prototype button works.

## 2. Walkthrough rules

1. Use a 45–60 minute review with the relevant process owners. If a role is not represented, record it as not reviewed.
2. Use the synthetic prototype only to discuss screen order, information hierarchy and interaction. It does not persist to ERPNext and does not post stock, GL, payment or tax data.
3. For each workflow, validate: actor/permission, entry trigger, required fields, validation/blocking, state transitions, exception handling, native ERPNext document, audit evidence and output.
4. Label every confirmed rule as **Owner-confirmed**, **Needs policy decision**, or **Needs external evidence**.
5. No legal/tax rule, customer qualification rule, credit policy, quarantine release, expiry override or financial approval threshold is accepted without the authorized owner/practitioner.
6. Capture a redacted screenshot or meeting note for each accepted scenario. Never include patient, customer, supplier, tax-ID, bank or credential secrets in public repository evidence.

## 3. Scenario acceptance sheets

### A. Goods receipt / GRN

**Suggested reviewers:** Purchasing lead, warehouse receiver, QA/quality lead, AP/finance.

Walk through:
1. Start from an open PO and confirm how the receiver finds the correct supplier, PO and receiving warehouse.
2. Enter physical received quantity, rejected quantity, UOM, delivery-note reference and receipt date.
3. For batch-controlled items, enter supplier batch/lot and expiry; for serial-controlled items, capture each unique serial.
4. Simulate short/over receipt, damaged goods, missing batch label, expired/short-dated stock and missing certificate.
5. Decide which conditions block receipt, create a quality hold, or permit a partial receipt.
6. Confirm when stock becomes saleable and which native ERPNext document/ledger records each transition.

Acceptance questions:
- Is Purchase Receipt the correct stock-posting document, and is Purchase Invoice separate?
- Who can accept, reject, quarantine and release goods?
- What evidence is mandatory before release?
- What are permitted over/short tolerances and who approves them?

**Must not assume:** physical arrival equals available stock; a prototype toast equals a submitted Purchase Receipt.

### B. Sales Order / Surat Pesanan

**Suggested reviewers:** Sales lead, sales supervisor, credit controller, regulatory/customer qualification owner.

Walk through:
1. Create an order from customer PO/SP and identify customer/site, ship-to, requested date and source document.
2. Confirm customer identity, license/qualification checks and expiry behavior.
3. Confirm price list/segment, discount floor, tax profile and who can approve price overrides.
4. Test credit within limit, over limit, overdue balance, expired customer permit and partial availability.
5. Decide whether each condition blocks, warns, routes for approval or allows backorder.
6. Confirm the native Sales Order and links to downstream picking, Delivery Note and invoice.

Acceptance questions:
- Which customer permits/licenses are required by customer type and transaction?
- Which source document is mandatory for a Surat Pesanan?
- What are credit-limit and overdue rules, and who may override them?
- Which price tiers, discount thresholds and tax profiles are authoritative?

**Must not assume:** inferred license checks, credit thresholds or price floors are approved policy.

### C. FEFO picking

**Suggested reviewers:** Warehouse lead, QA, inventory controller.

Walk through:
1. Select an approved Sales Order and show eligible stock by warehouse/bin.
2. Confirm FEFO ordering by earliest eligible expiry.
3. Verify expired, reserved, damaged, quarantined, quality-hold and recalled lots are excluded.
4. Apply customer-specific minimum remaining shelf-life requirements.
5. Simulate insufficient eligible quantity, missing expiry metadata and attempted override.
6. Confirm batch/serial identity follows the native Pick List/Delivery Note and stock ledger.

Acceptance questions:
- Is FEFO mandatory or configurable by item/customer?
- What is the minimum remaining shelf life by customer/product?
- Who can release a held/recalled lot, and what evidence/reason is mandatory?
- Are any overrides allowed? If yes, define role, approval and immutable audit trail.

**Must not assume:** P1 native expiry ordering proves custom quarantine/recall enforcement. Those are P3 tests.

### D. AR / collection / TTF

**Suggested reviewers:** AR accountant, collector, finance supervisor.

Walk through:
1. Open customer receivables by current, due and overdue aging.
2. Select an invoice and confirm original amount, outstanding, due date, branch and collector.
3. Record follow-up, promise-to-pay, dispute or deduction with evidence.
4. Record an incoming receipt and allocate it to one or more invoices.
5. Test partial payment, over-allocation, duplicate bank/reference, unidentified transfer and short payment.
6. Confirm the Odoo receivable/payment allocation and reconciliation reference; keep TTF document status distinct from cash receipt status. Verify the operational source document is traceable from Odoo.

Acceptance questions:
- What is the approved aging basis and escalation schedule?
- What constitutes valid TTF proof, and who verifies it?
- How are deductions, short payments, unidentified transfers and write-offs approved?
- Which Odoo payment, bank matching and reconciliation path is mandatory, and what ERPNext source reference must be retained?

**Must not assume:** a collector note or TTF attachment is equivalent to a reconciled receipt.

### E. Tax document queue / Coretax

**Suggested reviewers:** Tax preparer, tax reviewer, finance approver and Indonesian tax practitioner.

Walk through:
1. Select source invoices and tax period.
2. Review required counterparty/company identity and tax classification fields.
3. Validate DPP, discount, tax code/rate, rounding, duplicate and correction/replacement handling.
4. Identify whether Odoo's selected localization supports the exact workflow; verify official template/schema version and required XML/XLSX/converter output.
5. Review validation errors, maker-checker review and export evidence.
6. Demonstrate manual Coretax upload as a separate human action; capture acceptance/rejection evidence only after the official portal provides it.

Acceptance questions:
- Which Coretax workflow/template is in scope (e-Faktur, withholding, other)?
- Who owns template revision control and tax interpretation?
- What exact columns, data types, rounding and correction rules apply?
- Which Odoo role reviews/prepares the export, who performs manual Coretax upload, and how is portal status reconciled back to Odoo?

**Must not assume:** Odoo localization automatically covers every Indonesian tax workflow, API integration, automatic Coretax submission, legal tax correctness or portal acceptance. Current operating assumption is manual portal action with evidence capture.

### F. Equipment 360

**Suggested reviewers:** Service coordinator, technician lead, warehouse/serial controller, sales/customer support.

Walk through:
1. Find an equipment unit by item/model and unique serial.
2. Confirm customer/site, delivery, installation and commissioning events.
3. Review warranty start/end, service history and PM/calibration schedule.
4. Record a service visit and required parts, technician, result and attachment.
5. Test serial mismatch, site transfer, overdue calibration, warranty dispute and principal RMA.
6. Confirm which native Serial No, Asset, Maintenance/Service documents are authoritative and how the timeline links to them.

Acceptance questions:
- Which equipment classes require serial-level tracking?
- When does warranty start and what evidence proves handover/commissioning?
- Which PM/calibration intervals and technician qualifications apply?
- Which service records are required, and which ERPNext native DocTypes will be used?

**Must not assume:** the current Equipment 360 demo proves a live service-management implementation.

## 4. Cross-workflow decision register

Record each decision using this schema:

| Field | Required value |
|---|---|
| Decision ID | P2-DEC-001 onward |
| Workflow | GRN / Sales / FEFO / AR / Tax / Equipment |
| Rule or question | Exact business rule being decided |
| Decision | Confirmed rule, or explicitly unresolved |
| Evidence | Meeting note, approved SOP, redacted screenshot or official template reference |
| Decision owner | Named role/person in internal record (do not publish personal data) |
| Effective scope | Item/customer/company/branch/transaction type |
| Status | Owner-confirmed / Policy decision needed / External evidence needed |
| Follow-up owner and due date | Required for unresolved items |

## 5. Digikes evidence already available and how to use it

The seven owner-provided screenshots from 2026-12-16 are direct in-app evidence from the Apotek THT account. The owner has also clarified that their administrator is a direct Digikes user. Treat the screenshots and that administrator's first-hand operational knowledge as valid primary research inputs; do not ask the owner to resend the screenshots or dismiss them because the account label is Apotek THT.

The screenshots directly establish the captured shared application shell, navigation, product list, cashier/sales console and purchase-invoice entry patterns, including supplier, PO reference, tax type, receiving warehouse, expiry/batch-related item fields, discounts, other charges, notes and invoice upload/read action. They are not evidence for screens or rules that were not captured.

Use the administrator as the first process-user reviewer for the walkthrough. Ask them to distinguish: (a) workflows they personally use and can confirm; (b) workflows they know from their admin role but do not operate; and (c) Supplier/PBF-only workflows they cannot verify from the Apotek THT account. Record the source and confidence for each answer. The account type limits the scope of direct screen observation; it does not invalidate the evidence or prevent useful business validation.

Still mark as **Needs external evidence** only the specific rules/screens that cannot be confirmed by the administrator or available captures, such as PBF-specific Surat Pesanan/customer qualification and credit controls, distributor FEFO/recall, distributor AR/TTF, and role-specific warehouse/collector flows. These are targeted evidence gaps, not a blanket prerequisite to reviewing all six Lumivara workflows.

Minimum review method:
1. Walk through the seven existing screenshots with the administrator and confirm which steps match actual daily use.
2. Review the six Lumivara workflow prototypes against those confirmed patterns.
3. For each non-observed PBF-only rule, record **Needs external evidence**, a named follow-up owner and a bounded disposition; do not invent the rule.
4. Do not require a new Supplier/PBF account merely to accept the shared UX patterns or the Apotek-side workflows that the administrator can substantiate.

## 6. Sign-off record

Do not fill this section by inference. Complete it during the review.

| Workflow | Reviewer role present | Outcome | Evidence reference | Open decisions |
|---|---|---|---|---|
| GRN | Pending | Pending | Pending | Pending |
| Sales Order / SP | Pending | Pending | Pending | Pending |
| FEFO picking | Pending | Pending | Pending | Pending |
| AR / collection / TTF | Pending | Pending | Pending | Pending |
| Tax document queue | Pending | Pending | Pending | Pending |
| Equipment 360 | Pending | Pending | Pending | Pending |

Overall P2 business decision: **PENDING ADMINISTRATOR / PROCESS-USER WALKTHROUGH**  
Process-user source: Owner's existing Digikes administrator (direct user); confirm reviewer identity/role in the internal record.  
Review date: Pending  
Existing Digikes evidence: **7 owner-provided Apotek THT in-app screenshots — AVAILABLE AND VALID WITH SCOPE LIMITS**  
Supplier/PBF-only evidence: **TARGETED GAP — not a blanket P2 blocker; record specific unknowns and disposition**  
Conditions / deferred items: Pending

## 7. P2 exit criteria

P2 business acceptance may be closed only when:
- all six workflow outcomes are recorded;
- every critical rule has an owner and evidence or is explicitly deferred with an accountable owner;
- unresolved [I]/[V] rules are not silently treated as approved;
- Existing Apotek THT screenshots and administrator first-hand knowledge are reviewed and cited for the workflows they substantiate; any PBF-only evidence gap is specifically recorded and deferred/assigned with owner approval;
- ADR-001 remains the accepted architecture direction, subject to any recorded owner decision;
- no one represents the synthetic prototype as production-ready or ERPNext-integrated.

P2 closure does not authorize P3 implementation to invent policy. P3 may proceed only against approved rules; unresolved rules must remain explicit blockers or bounded implementation assumptions with owner approval.
