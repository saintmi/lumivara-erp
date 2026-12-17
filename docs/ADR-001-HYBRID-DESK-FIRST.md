# ADR-001 — Hybrid Desk-First Frontend Architecture

- Status: **Accepted as the technical architecture baseline; owner/process-user validation and Supplier/PBF evidence remain business acceptance gates**
- Date: 2026-12-17
- Scope: Lumivara ERP frontend architecture on Frappe/ERPNext v16
- Supersedes: None

## Context

Lumivara needs fast Indonesian distribution workflows while retaining ERPNext as the operational system of record. A standalone SPA would duplicate authentication, authorization, search, document lifecycle, attachments, print and audit behavior. Pure Desk would preserve native behavior but may not provide the interaction speed needed for high-frequency receiving, order entry and picking.

Evidence currently available:
- Seven owner-supplied Digikes screenshots are from an **Apotek THT** account. They support shared-shell, navigation, product-list, cashier and purchase-entry interaction patterns only; they do not establish Supplier/PBF workflow behavior.
- Frappe Desk natively provides metadata-driven list, form, report, workspace, search and timeline capabilities. See [Frappe Desk documentation](https://docs.frappe.io/framework/user/en/desk).
- Odoo's distribution/inventory documentation demonstrates operation-specific lot/serial requirements, traceability, receipt/delivery assignment, and barcode-first/optional-manual fallback patterns. These are workflow benchmark references, not a proposal to install Odoo. See [lot and serial tracking](https://www.odoo.com/documentation/19.0/applications/inventory_and_mrp/inventory/management/lots_serial_numbers.html), [barcode handling](https://www.odoo.com/documentation/19.0/applications/inventory_and_mrp/barcode/setup/serial_numbers_lots.html), and [expiration dates](https://www.odoo.com/documentation/19.0/applications/inventory_and_mrp/inventory/product_tracking/expiration_dates.html).

## Decision

Adopt **Option C — Hybrid Desk-first** as the architecture baseline.

1. ERPNext/Frappe remains the system of record and owner of document lifecycle, permissions, workflow, attachments, audit timeline, print, reports and accounting postings.
2. Use native Desk for standard DocType lists/forms, masters, reports, attachments, print formats, workflow inboxes and administrative configuration wherever task acceptance is met.
3. Build a single Lumivara Frappe app and shared UX shell (workspaces, navigation, theme tokens, status vocabulary, reusable widgets).
4. Build custom Frappe pages only for high-frequency/domain-specific consoles where measured task tests show a material gain: SP/Sales Order, GRN/receiving, FEFO pick, AR/TTF collection, tax document queue and Equipment 360.
5. Custom pages call permission-checked whitelisted Frappe methods and submit/update native DocTypes. They must not create a second source of truth or bypass native validations, workflow, GL or stock ledger.
6. No separate SPA is authorized by this ADR.

## Options considered

| Option | Decision | Rationale |
|---|---|---|
| Pure Desk | Not selected as the sole UX | Keep native Desk strengths, but allow targeted consoles for high-frequency tasks |
| Separate SPA | Rejected for current scope | Duplicates security/session/document capabilities and creates a second frontend deployment/maintenance surface |
| Hybrid Desk-first | **Selected** | Preserves native platform capabilities while allowing focused operational UX |

## Screen allocation

| Area | Default implementation |
|---|---|
| Customer, supplier, item, price list, chart of accounts, tax profile | Native Desk DocTypes |
| PO, Purchase Receipt, Purchase Invoice, Sales Order, Delivery Note, Sales Invoice, Payment Entry | Native DocTypes and workflow; custom console may assist entry but must submit native documents |
| GRN receiving/QC | Custom Frappe page for scan/lot/serial/expiry/variance; native Purchase Receipt remains source record |
| FEFO picking | Custom Frappe page for eligible-batch recommendation and explanation; server-side allocation and native stock transaction |
| AR aging, payment allocation, TTF follow-up | Native accounting documents/reports plus targeted collection queue |
| Tax document preparation | Custom queue and versioned export/validation services; native invoices and GL remain authoritative |
| Equipment 360 | Custom read-oriented timeline aggregating native Serial No, customer/site, warranty, service and calibration records |
| Reports, print, attachments, audit history | Native Desk unless a demonstrated task gap exists |

## Mandatory architecture constraints

- All write paths enforce Frappe permissions and server-side validation; UI-only checks are insufficient.
- Every custom action ends in a native document or auditable event.
- No client-side direct database access and no alternate accounting ledger.
- No custom FEFO/quarantine/recall claims until server-side rules and negative tests exist.
- Tax export status distinguishes prepared, reviewed, downloaded and manually imported/accepted; no automated Coretax API assumption.
- Indonesian terminology and role access are configuration-backed and permission-tested.
- Reusable components only; avoid one-off CSS and duplicate widgets.

## Reconsideration gate

Reconsider a scoped SPA only if representative user tests demonstrate that more than two of the five core distribution flows fail the agreed task-time/error/accessibility thresholds after hybrid remediation, and a new ADR proves the benefit outweighs duplicated auth, permission, search, document and maintenance costs.

## P2/P7 acceptance dependencies

The automated technical baseline is accepted: static validation and Chromium interaction run #11 passed. This does not close business acceptance. Owner/process users must validate workflow fields, states, roles, exceptions and outputs; Supplier/PBF-specific evidence must be obtained or explicitly deferred. The ≥90% Digikes comparison target and task-time/user satisfaction tests are measured during P7 UAT, not asserted from synthetic prototype data.
