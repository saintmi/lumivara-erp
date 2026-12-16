# Lumivara ERP — Digikes UX Reference Screen Inventory

Last updated: 2026-12-16

Evidence source: seven mobile-browser screenshots of `app.digikes.com` supplied by the Lumivara owner on 2026-12-16. The visible organization context is **Apotek THT**. Treat these as direct evidence of the captured screens only; they are not a substitute for Digikes Supplier/PBF access.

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

The captures do **not** establish PBF/PBAK workflows, supplier/distributor-specific roles, SP entry, customer license validation, credit-limit enforcement, FEFO allocation, distributor TTF collections, recall handling, serial equipment traceability, service/calibration, desktop layouts, keyboard shortcuts, permissions, approval rules, exact validation, persistence or accounting postings.

Do not copy Digikes branding, illustrations, colors as a fixed brand specification, source code or proprietary assets. Reproduce useful interaction principles with Lumivara's own design system and domain model.

## Next evidence required

1. Digikes Supplier/PBF dashboard and navigation under owner/admin, sales, warehouse and collector roles.
2. Purchase order → receipt → supplier invoice sequence, including batch/expiry entry and tax handling.
3. Sales order/SP → credit/customer qualification checks → picking/delivery → invoice.
4. Batch stock, FEFO picking, stock opname, return and recall.
5. AR/TTF collection, tax document status, finance reports and user permissions.
6. Desktop captures for list, transaction console, detail, approval and finance/tax workspaces.
