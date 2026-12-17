# Lumivara ERP — Digikes UX Reference Screen Inventory

Last updated: 2026-12-16

Evidence source: seven mobile-browser screenshots of `app.digikes.com` supplied by the Lumivara owner on 2026-12-16. The visible organization context is **Apotek THT**. The owner confirms their administrator is a direct Digikes user. Treat screenshots as direct evidence of captured screens and use the administrator's first-hand knowledge to validate actual workflows they operate/administer. This is valid primary research with an account-scope boundary; it is not evidence for unobserved Supplier/PBF-only screens.

Evidence legend: **[U]** user-provided screenshot observation · **[I]** Lumivara design implication/inference · **[V]** requires further validation.

## Captured screens

| ID | Screen | Evidence | Lumivara implication | Validation status |
|---|---|---|---|---|
| DG-U01 | Home | [U] Greeting, welcome copy, help/tutorial and support actions, large announcement/visual cards | [I] Role-aware home with useful help and operational announcements; prioritize KPIs/tasks over promotions | [V] Need distributor-owner and operational dashboards |
| DG-U02 | Navigation drawer | [U] Organization identity, feature search, expandable module groups, selected group panel, scrollable drawer | [I] Searchable grouped navigation with clear active/expanded states and responsive drawer | [V] Desktop behavior, role-based menu and complete module hierarchy |
| DG-U03 | Product list | [U] Page title, QR/add actions, search, filter, download/print utilities, dense table showing product, SKU and rack/location | [I] Search-first master list with SKU and location visible; configurable columns and mobile strategy | [V] Distributor item fields, serial/batch columns, bulk actions and filters |
| DG-U04 | Cashier / sales console | [U] Session code, product search, cart grid, large running total, separate totals panel, discount mode (%/Rp), promotion, service, packaging, shipping, other charges, fixed bottom action bar and PKP indicator | [I] Purpose-built sales console; separate line entry from financial summary; discount mode and contextual status; adapt charges to distributor business | [V] Distributor sales order/invoice, price tiers, credit check, tax, delivery and accounting behavior |
| DG-U05 | Purchase invoice entry | [U] Supplier and create shortcut, PO number, tax type, receiving warehouse, item grid with expiry and batch-related columns, add-products shortcut, subtotal refresh, invoice discount (%/Rp), cashback, other charges, notes, PKP status and upload/read invoice action | [I] Structured purchase form with key header fields, batch/expiry-aware lines, separate totals, attachments and assisted extraction with review | [V] Whether purchase invoice and receipt are separate; actual batch/lot validation, OCR behavior, approval and GL posting |

## Cross-screen patterns

- [U] A persistent top bar carries navigation/session context and utility/notification actions.
- [U] Search is prominent in navigation, product master and cashier.
- [U] Navigation is grouped and expandable, with the active group visually distinct.
- [U] Primary actions are visually prominent; supporting actions are grouped near the relevant page content.
- [U] Transaction line entry and financial totals/adjustments are separate visual regions.
- [U] Mobile tables can overflow horizontally; a fixed bottom action strip is used on the cashier screen.
- [U] Session code and PKP status are surfaced in the working context.

## Explicit non-assumptions

The captures do **not by themselves** establish PBF/PBAK-only workflows, supplier/distributor-specific roles, SP entry, customer license validation, credit-limit enforcement, distributor FEFO allocation, distributor TTF collections, recall handling, serial equipment traceability, service/calibration, desktop layouts, keyboard shortcuts, permissions, approval rules, exact validation, persistence or accounting postings. The direct-use administrator may substantiate some process details from first-hand knowledge; distinguish their personal operational knowledge from screens directly observed in the screenshots.

Do not copy Digikes branding, illustrations, colors as a fixed brand specification, source code or proprietary assets. Reproduce useful interaction principles with Lumivara's own design system and domain model.

## Next evidence required

1. Walkthrough with the owner's direct-use administrator: confirm actual role, tasks, fields, statuses, exceptions and permissions they operate/administer.
2. Targeted confirmation only where administrator knowledge/screens do not cover supplier/PBF purchase order → receipt → supplier invoice and batch/expiry handling.
3. Targeted confirmation of distributor SP/customer qualification/credit, picking/delivery, FEFO, return/recall and AR/TTF only if these are required in Lumivara's scope and cannot be verified from the admin's first-hand knowledge.
4. Desktop captures or live walkthrough for responsive/desktop behavior if that materially affects the chosen Lumivara UI; do not block review of already captured mobile patterns.


## Six-workflow prototype inventory — 2026-12-17

The initial six workflows are specified in [P2_WORKFLOW_SPECIFICATION.md](P2_WORKFLOW_SPECIFICATION.md) and demonstrated with synthetic data in [the P2 prototype](../prototypes/p2/index.html). These rows are design proposals, not observed Digikes Supplier/PBF screens:

| Workflow | Proposed primary actor | Core interaction | Evidence class |
|---|---|---|---|
| GRN / receiving | Purchasing, warehouse, quality | PO-linked receipt, lot/expiry/serial capture, variance and hold/release | [I]/[V] |
| Sales Order / SP | Sales, sales supervisor, finance approver | Customer qualification, credit/price checks, order approval | [I]/[V] |
| FEFO picking | Warehouse, supervisor, QA | Eligible batch recommendation, expiry and hold explanation, traceable allocation | [I]/[V] |
| AR / collection / TTF | AR accountant, collector, finance supervisor | Aging, follow-up, receipt allocation and TTF evidence | [I]/[V] |
| Tax document queue | Tax preparer, reviewer, finance approver | Workflow-specific validation, review and XML/XLSX preparation | [I]/[V] |
| Equipment 360 | Service coordinator, technician, sales | Serial lifecycle, installation, warranty, PM and calibration | [I]/[V] |

The current clickable prototype is synthetic/offline. It does not establish persistence, role permissions, accounting postings, tax correctness or live workflow rules.
