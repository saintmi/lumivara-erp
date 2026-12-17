# Lumivara ERP — UX & Frontend Specification

Last updated: 2026-12-16 · Status: UX specification baseline; roadmap governs phases and provisional frontend decisions

Companions: [SCREEN_INVENTORY.md](SCREEN_INVENTORY.md) (screen-by-screen specs) · [ARCHITECTURE.md](ARCHITECTURE.md) (ADR-001) · [ROADMAP.md](../ROADMAP.md)

---

## 1. Digikes research — what we know, and how we know it

### 1.1 Evidence method

Evidence classes used below:

- **[O] Observed** — read directly from Digikes' public web properties.
- **[D] Documented** — stated by Digikes' own product pages or published editorial site.
- **[U] User-provided screen evidence** — visible directly in screenshots supplied by the Lumivara owner on 2026-12-16. These establish only what is visible in those captures, not unseen behavior.
- **[I] Inferred** — UX pattern inferred from observed/documented evidence.
- **[V] Requires validation** — must be confirmed with legitimate PBF/PBAK trial access or further user-provided evidence before build decisions.

We have not independently logged into or explored the Digikes application. The seven owner-provided screenshots are direct in-app evidence from the **Apotek THT** account. The owner has clarified that their administrator is a direct Digikes user; their first-hand knowledge is an additional primary research source for workflows they actually use or administer. The account context limits claims about unobserved Supplier/PBF-only screens, but does not invalidate the screenshots or the administrator's relevant knowledge. No proprietary source code or assets were copied.

### 1.2 What Digikes is [O/D]

- Products for: Apotek, Klinik, Toko Alat Kesehatan, **Pedagang Besar Farmasi (PBF)**, **Pedagang Besar Alkes (PBAK)**, distributor umum, RS, Puskesmas [O — site segments list].
- Web application + mobile app ("Gunakan smartphone/tablet untuk penggunaan harian atau hanya untuk monitor") [O].
- Digikes Supplier launched explicitly for PBF/PBAK distribution (announced 2025; marketing materials reference "Faktur AI", "Dashboard Real-Time", "Notifikasi ED & Low Stock") [D].
- Claimed footprint: 1,800+ active outlet partners across 36 provinces (per Okt 2026) [D — vendor claim, not independently verified].

### 1.3 Documented feature set of Digikes Supplier [D]

From the official PBF product page (digikes.id/software-pbf):

| Feature | What it implies for UX |
|---|---|
| Surat Pesanan AI — photo of a handwritten SP becomes a sales order in ~30 s (claimed 99% accuracy) | Order-entry flow must be fast, forgiving, and verification-centric (review-then-submit) |
| Deteksi izin pelanggan otomatis — warns/popup when a customer's pharmacy license (SIA) is expired before transacting | Proactive compliance interruptions at the moment of order entry, not batch audits afterwards |
| Automatic credit limit management — rejects new orders above the customer's limit | Credit state visible on order screen; blocking is deterministic and explained |
| One-click e-Was & e-reports formatted for Kemenkes/BPOM | Regulatory outputs are one click from the data, not report-building exercises |
| Smart forecasting for procurement | Procurement suggestions live where purchasing staff work |
| Expiry (ED) notifications | Expiry alerts reach the right role with actionable drill-down to batches |
| Drug distribution tracking with complete audit trail | Every transaction traceable; history surfaces on records |
| Financial reports & VAT auto-calculation, e-Faktur ready | Tax states (faktur status) visible on invoices themselves |
| Tiered pricing (HNA per segment: apotek/klinik/loyal) | Price applied automatically by customer segment; visible and explainable on lines |
| TTF — digital receipt documentation of billing by salespeople/collectors | AR collection events are recorded as first-class objects with proof |
| Role-based access (admin/salesman/collector), audit trail, encryption, daily backup | Role-scoped navigation and data visibility |

From the PBAK editorial article [D]: per-batch & expiry recording on every transaction; stock opname with per-batch reconciliation; customer qualification warnings at transaction time; CDAKB-oriented traceability (serial/nomor bets, izin edar, consumer trace), FEFO for expiring goods, separated storage zones (sellable/quarantine/recalled/expired), installation records with qualification results.

### 1.4 UX analysis against the required 18 aspects

| # | Aspect | Finding | Class |
|---|---|---|---|
| 1 | Main application layout | Web-first, monitor-anywhere philosophy; mobile positioned for daily use **or monitoring** → dashboard-centric layout optimized for glanceable status | D/I |
| 2 | Sidebar & navigation hierarchy | Module-based navigation implied by feature groups (penjualan, pembelian, stok, piutang, laporan); exact hierarchy unseen | I/V |
| 3 | Dashboard | "Dashboard Real-Time" — live stock & transaction updates as headline capability | D/I |
| 4 | Header & global search | Not documented | V |
| 5 | Workspace structure | Segmented by business type (PBF vs PBAK vs apotek) rather than one generic workspace | I |
| 6 | Data tables | Fast input emphasized (faktur pembelian entry with price analysis, "input Surat Pesanan dalam hitungan detik") → dense, keyboard-driven tables | I |
| 7 | Search/filter/sort | Master database usage (5,000+ drug master) implies strong item search & duplication of master data to avoid re-entry | D/I |
| 8 | Forms & input patterns | AI-assisted entry + verification step (APJ checks uploaded SP before order confirmation) | D/I |
| 9 | Detail pages | Audit-trail emphasis implies visible history on documents | D/I |
| 10 | Transaction workflows | Order → credit check → license check → delivery/invoice chain with status visible (piutang reports auto-generated) | D/I |
| 11 | Modals/dialogs | License-expiry popups documented ("notifikasi sebelum transaksi") | D |
| 12 | Notifications | ED (expiry date) & low-stock notifications; license expiry notifications | D |
| 13 | Approval workflows | APJ verification step on SP; credit-limit override behavior unseen | D/V |
| 14 | Status indicators | Faktur keluaran export button; piutang status — invoice/payment states visible | I |
| 15 | Reports & charts | Laporan keuangan "sederhana tapi lengkap"; per-batch opname; price comparisons between PBFs | D |
| 16 | User & permission management | Explicit RBAC roles: admin, salesman, collector | D |
| 17 | Responsive behavior | Web works on PC/laptop/tablet/smartphone; offline claim for POS app | D |
| 18 | Mobile experience | Mobile app for daily use & monitoring; field collection via TTF documentation | D |

### 1.5 What trial access must confirm [V]

Request exactly the following from Digikes (free trial offered on site) or from the owner's user-provided recordings:

1. Trial account with **PBF/PBAK** profile and roles: owner/admin, sales (SP entry), collector, warehouse.
2. Screens: dashboard; Surat Pesanan entry incl. AI flow; faktur pembelian entry (price analysis); stok per batch & ED views; stock opname per batch; faktur penjualan + e-faktur export; piutang & TTF collection screens; retur; laporan; user/role settings; mobile app top 5 screens.
3. Interaction recordings: SP upload→verify→submit; license-expiry popup; credit-limit rejection; batch selection during delivery; opname flow.
4. Printed/exported sample documents (faktur, surat jalan) for structure reference (not design copying).

Until then, Lumivara designs from the documented feature semantics (§1.3) and Frappe-native patterns; no unseen screen is copied or asserted.


### 1.6 Owner-provided in-app screenshots [U] — inspected 2026-12-16

The owner supplied seven mobile-browser screenshots from `app.digikes.com`. The visible account label is **Apotek THT**. The captures show the following:

| Screen captured | Directly visible evidence | Lumivara design implication | Boundary |
|---|---|---|---|
| Home | Greeting/welcome panel, help/tutorial action, support action, large visual/announcement cards | Home should have a role-specific welcome/operations area, contextual help and a small number of useful announcements; avoid making promotional banners the primary ERP content | Apotek home, not distributor dashboard |
| Main navigation drawer | Slide-over blue navigation panel, organization identity, in-menu feature search, grouped expandable modules, selected group shown as a light panel, long vertical scroll | Use a searchable, grouped navigation drawer with clear expanded/selected states; keep Lumivara's own visual identity and avoid excessive nested scrolling | Exact role-dependent menu and desktop behavior unknown |
| Product list | Large page title; QR and add actions; search; filter; utility actions including download/print; dense tabular rows with product name, SKU and rack/location; horizontal table overflow | Master-data list should combine prominent search/filter/create, useful utility actions, dense readable rows and explicit SKU/location; on mobile use prioritized columns or deliberate horizontal scroll with visible affordance | Captured columns are pharmacy-oriented; Lumivara needs medical-device, batch and serial columns |
| Cashier / sales console | Persistent top bar with session code and utility/notification icons; prominent product search; cart grid with horizontally arranged columns; large total; separate summary panel with invoice discount toggle (%/Rp), promotion, service, packaging, shipping and other costs; fixed bottom action toolbar; PKP status indicator | High-frequency transaction screen should keep product lookup and running total prominent, separate line-entry from totals/charges, support percentage or fixed-amount discounts, and preserve key actions in a reachable toolbar. Lumivara should adapt charges to distributor sales (freight, installation, handling, insurance, other approved charges) | Pharmacy POS-specific fields (service/packaging/promo) are not requirements by themselves; distributor workflow and accounting treatment must determine Lumivara fields |
| Purchase invoice entry | Strong page title with back/save actions; supplier lookup plus create shortcut; purchase-order number; invoice tax type; receiving warehouse; line grid with product, expiry date and partially visible batch column; add-products shortcut; subtotal refresh; invoice discount (%/Rp), cashback, other charges and notes; PKP status; invoice upload/read action | Purchase invoice/receipt workflow should make supplier, PO reference, tax treatment and receiving warehouse visible at the top; item rows must capture expiry and batch where applicable; totals/discount/charges/notes belong in a distinct summary area; support attachment capture and assisted data extraction only with human verification | Screenshot does not prove OCR accuracy, approval behavior, or whether invoice and physical receipt are one or separate transactions |

#### 1.6.1 Shared interaction patterns observed

1. **Persistent application chrome:** a compact top bar remains visible across screens, carrying navigation/session context, notifications and user/utility actions.
2. **Search-first operation:** product lookup is prominent on both the product list and cashier screen; navigation itself also has feature search.
3. **Grouped module navigation:** modules expand/collapse, and the active group is visually distinguished from the rest of the drawer.
4. **Action hierarchy:** primary actions (add/save) are visually prominent; secondary utilities (filter, download, print, refresh) are grouped near the relevant content.
5. **Transaction separation:** line items and financial totals/adjustments are visually distinct rather than mixed into one undifferentiated form.
6. **Mobile compromises are explicit:** wide tables use horizontal overflow; the bottom action strip keeps frequent actions reachable. Lumivara should test whether responsive cards/priority columns are better for each workflow rather than copying horizontal overflow everywhere.
7. **Operational context is surfaced:** session code and PKP status are visible without opening settings.

#### 1.6.2 What these screenshots do not establish

- They do not show Digikes Supplier/PBF-specific screens, including SP/customer qualification, distributor credit control, warehouse receiving, batch FEFO allocation, distributor AR collection/TTF, serial-number equipment handling or service management.
- They do not establish desktop layout, keyboard shortcuts, exact field validation, role permissions, workflow approvals, persistence, backend behavior, or accounting postings.
- The cashier and purchase screenshots do not establish that all displayed amounts/charges map to equivalent Lumivara accounting concepts.
- The screenshots are reference evidence for interaction patterns only. Lumivara must implement its own domain model, terminology, visual identity and accessible responsive behavior.

## 2. UX target and principles

**Target:** ≈90% workflow-quality similarity with Digikes Supplier for the distribution core (order entry, receiving, inventory, AR collection), measured by task-based acceptance (see §8), not pixel copying.

Principles (encoded from the roadmap + Digikes findings):

1. **Operational speed first.** Daily transactions (SP, GRN, delivery) must be completable in seconds-to-minutes with keyboard, scan and defaults — AI/OCR-assisted entry is a post-MVP enhancement, the verification-centric pattern is the baseline.
2. **Compliance is proactive, not archival.** License expiry, credit limit, expired batches and calibration due dates interrupt the transaction at the right moment with an explanation and a permitted override path.
3. **Status is always visible.** Every document shows its workflow state; every invoice shows its faktur/tax state; every batch shows its expiry.
4. **One screen per job.** Operational consoles (order entry, GRN, picking, opname) are purpose-built pages, not generic form mazes.
5. **History on the record.** Timeline of related documents, payments, service events on every detail page.
6. **Role-scoped everything.** Navigation, dashboards, actions and data scoped by role; approval inboxes instead of hunting.
7. **Indonesian first.** Default UI language `id`; terminology follows Indonesian distribution practice (Surat Pesanan, Surat Jalan, Faktur Pajak, Bukti Terima); English kept as secondary.
8. **Own identity.** Lumivara design system (§5) — no Digikes branding/assets.

## 3. Frontend architecture — options and decision (ADR-001)

| Option | Description | Pros | Cons |
|---|---|---|---|
| A. Pure Frappe Desk | Use Desk lists/forms/workspaces as-is with theme + custom fields | Fastest; zero duplication of auth/permissions/search; upgrade-safe | Generic UX; heavy flows (GRN, picking) not optimized; brand ceiling |
| B. Separate SPA | frappe-ui/React app consuming REST/RPC | Total control, app-store-grade UX | Rebuilds auth/session/permissions/search/print; double maintenance; upgrade risk; violates "no premature separate frontend" roadmap rule |
| C. **Hybrid (provisional default)** | Desk as backbone + Lumivara app providing: custom workspaces, branded theme (design tokens), purpose-built custom pages for high-frequency flows, frappe-ui widgets embedded | 80/20: native muscle where it is strong (lists, reports, audit), custom where Digikes-quality speed is needed; one deployment; progressive | Requires disciplined pattern library to avoid one-off pages |

**Decision:** Option C is adopted as the technical baseline by [ADR-001](ADR-001-HYBRID-DESK-FIRST.md). It does not authorize a separate SPA. **Escalation gate:** if the clickable prototype shows Desk cannot meet the §8 acceptance thresholds for >2 of the 5 core flows even after hybrid remediation, a scoped SPA for those flows only is reconsidered with a new ADR. This keeps the roadmap rule "do not prematurely commit to a separate stack".

Technical shape of Option C:

- Workspaces: `lumivara.ux_shell.workspace` JSON fixtures (Home, Sales, Buying, Inventory, Equipment Service, Finance, Tax Indonesia, Reports, Administration).
- Theme: CSS-variable design tokens (§5.1) shipped by the app; branding via app assets.
- Consoles: Frappe **custom pages** (`www/`-style, whitelisted methods) using frappe-ui components + `frappe.call` against whitelisted server methods — same session, same permissions, no API surface duplication.
- Widgets: KPI cards, status badges, timeline strips shared via a component library in `ux_shell/widgets`.
- Everything else (lists, forms, reports, print, attachments, email): native Desk, configured.

## 4. Application shell

### 4.1 Navigation map

```
Lumivara shell
├── Home (role-default dashboard; switchable: Eksekutif / Operasional / Keuangan)
├── Sales (Penjualan)
│   ├── Dashboard ringkas · Pelanggan · Pesanan (SP) · Pengiriman (SJ) · Faktur · Retur · Piutang (TTF) · Penawaran
├── Buying (Pembelian)
│   └── PR (Permintaan Beli) · RFQ/Quote Supplier · PO · Penerimaan Barang (GRN) · Faktur Pembelian · Retur Supplier · Utang
├── Inventory (Stok)
│   └── Saldo stok · Batch & ED · Serial · Picking (FEFO) · Transfer · Opname · Karantina/Hold · Recall · Penyesuaian · Reorder
├── Equipment Service (Layanan Alkes)
│   └── Registry Alat · Instalasi & Commissioning · Serah Terima · Garansi · PM (Jadwal) · Kunjungan Servis · Kalibrasi · Kontrak AMC · Biaya Servis
├── Finance (Keuangan)
│   └── Dashboard · Kas & Bank · Piutang · Utang · Jurnal · Rekonsiliasi Bank · Aset · Anggaran · Laporan Keuangan
├── Tax Indonesia (Pajak)
│   └── Dashboard PPN · Profil Pajak Pihak · Antrean Faktur Keluaran (XML) · Status Faktur (Import) · Rekonsiliasi PPN · Register PPh · Koreksi/Penggantian
├── Reports (Laporan)
│   └── Penjualan · Pembelian · Stok & ED · Servis · Keuangan · Manajemen
└── Administration
    └── Pengguna & Peran · Alur Persetujuan · Log Audit · Pengaturan Sistem
```

Entry pattern: each module = Frappe Workspace with (1) a 2–4 KPI strip, (2) shortcut grid of top documents, (3) link groups as above, (4) pinned reports.

### 4.2 Shell elements

| Element | Specification |
|---|---|
| Sidebar | Collapsible (icons on collapse), 240 px expanded; workspace order fixed as §4.1; group labels collapse to sub-links; active module highlighted with 3 px left accent bar |
| Header | 48 px: (1) hamburger (mobile), (2) breadcrumb (module › document), (3) global search (⌘K / Ctrl-K — Frappe awesome bar configured to index customers, items, batches, serials, invoices), (4) quick-create (+) menu with role-filtered actions (New SP, New GRN, New Service Visit…), (5) notifications bell with badge (workflow assignments + alerts), (6) user menu (profile, language id/en, dark/light, logout) |
| Workspace selector | Workspace tabs/pills under header on Home; persistent "recent documents" rail on all workspaces |
| Breadcrumbs | Always present on documents: `Module › DocType › Name (title)`; clicking module returns to workspace |
| Notifications | Inbox = workflow assignments (approval queue) + system alerts (ED, credit, license, calibration, reorder) + mentions; each item deep-links to the record; mark-read/auto-dismiss on action |
| Quick actions | Workspace-level action bar per module (e.g., Sales: "Buat SP", "Catat TTF", "Kirim Faktur") reflecting the 3 most common jobs of the module |
| Global search | Typeahead across configured DocTypes; shows type badge; Enter opens record; supports `:draft`, `:today` filters as native |
| Status language | Single canonical status vocabulary across modules (Draf / Perlu Persetujuan / Disetujui / Diproses / Sebagian / Selesai / Dibatalkan) mapped per DocType in SCREEN_INVENTORY |
| Empty states | Every list/console shows: illustration-free friendly text + the primary action (e.g., "Belum ada SP hari ini" + [Buat SP]) |
| Responsive | ≥1280 full; 768–1279 sidebar collapses to icons; <768 bottom-sheet navigation + mobile dashboards; consoles designed mobile-first where field staff use them (service visits, TTF) |

### 4.3 Navigation behavior rules

- Drilling: Dashboard KPI → click → filtered list (pre-applied filter chip visible) → record → record's connection rail (linked docs) → related list.
- Every operational console ends in a **document** (never floating state) so history/audit/print remain native.
- Approval actions never leave the inbox context: approve/reject inline with comment box; opens document in new tab for detail.
- Unsaved-changes guard on all custom pages (see §7.6).

## 5. Design system

### 5.1 Design tokens

| Token group | Values |
|---|---|
| Brand color | Primary `#0F766E` (teal-700); hover `#115E59`; active/tint `#CCFBF1` |
| Accent | Action blue `#2563EB` (links/secondary buttons); interactive focus ring `#0F766E @30%` |
| Status | Success `#16A34A` / bg `#DCFCE7`; Warning `#D97706` / bg `#FEF3C7`; Danger `#DC2626` / bg `#FEE2E2`; Info `#0284C7` / bg `#E0F2FE`; Neutral `#6B7280` / bg `#F3F4F6` |
| Neutrals | Background `#F8FAFC`; surface `#FFFFFF`; border `#E2E8F0`; text primary `#0F172A`; secondary `#475569`; disabled `#94A3B8` |
| Typography | Font: Inter (Latin) with system fallback; UI default language `id`. H1 20/28 semibold; H2 16/24 semibold; body 14/20 regular; table 13/18; caption 12/16 medium |
| Spacing | 4 px base: 4/8/12/16/24/32/48 |
| Grid | 12-column, 24 px gutter, max content width 1440 px |
| Radius | Inputs/buttons 6 px; cards/modals 8 px; badges pills |
| Elevation | shadow-1 `0 1px 2px rgba(15,23,42,.08)`; shadow-2 (modal) `0 8px 24px rgba(15,23,42,.16)` |
| Density | Default row height 36 px (compact); dashboards airy (48 px cards) |

Implementation: tokens as CSS variables overriding Frappe theme variables in `ux_shell/theme`; component classes in the app stylesheet; no site-level inline CSS.

### 5.2 Component specifications

| Component | Specification |
|---|---|
| Buttons | Primary (brand, key action per screen), Secondary (border), Ghost (toolbar), Danger (destructive, confirm-required); loading spinner state; disabled at 40% opacity; icon-only variants with tooltip |
| Inputs | Label top-left (required = asterisk); help text 12 px; error text `#DC2626` with icon below field; inline validation on blur + on submit; character/number formatting hints (e.g., thousand separators, NPWP format `##.###.###.#-###.###`) |
| Select / Link lookup | Frappe link fields with typeahead; custom pages use combobox with search + create shortcut (permission-aware); display code + name |
| Date/time pickers | Native Frappe date control; expiry-context fields show days-until-expiry hint; period selectors use month picker on reports |
| Tables | Sticky header; zebra off, row hover on; sortable columns (numeric right-aligned); column visibility & reorder (v16 native); filter chips row above; pagination 25/50/100; bulk-select with action bar (print, submit, approve, export); cell badges for status; row context via right-click (v16 native) |
| Cards | KPI card: label 12 px, value 24/32 semibold, delta vs period (▲/▼ with status color), click → filtered list; section card: title + "Lihat semua" link |
| Badges | Status pill mapping table per module (canonical vocabulary §4.2); ED badge shows `ED dalam N hari`; tax badge shows faktur state (Belum Difaktur / XML Dibuat / Disetujui DJP / Koreksi) |
| Tabs | Document tabs: Detail / Lampiran (attachments) / Riwayat (timeline) / Terhubung (connected docs) / Pajak (where applicable); long forms split by logical sections, not vertical scrolling |
| Modals | Max 720 px (small) / 1040 px (wide table dialogs); destructive = red primary; forms in modals never exceed 6 fields — otherwise route to full page |
| Toasts | Bottom-right, 4 s auto-dismiss; success/warn/error variants; error toasts include "Detail" expander with the server message |
| Empty / loading / error | Empty: message + primary action; loading: skeleton rows (tables) / shimmer cards; error: inline banner with retry + support hint |
| Timeline | Unified "Riwayat" component: version changes, comments, emails, payments, status transitions, tax events, service events — newest first, filterable |
| Print preview | Print format preview modal with paper-size selector and download PDF |

## 6. Page templates (8 standard templates)

| Template | Layout | Header | Content | Actions | Validation & states | Responsive |
|---|---|---|---|---|---|---|
| T1 Dashboard | 12-col grid: 4 KPI row → 2 chart panels → 3 alert/task panels | Workspace title + period selector (Hari/Minggu/Bulan/Custom) + company/branch selector | KPI cards, charts (clickable), task lists (approval inbox, ED top-10, calibration due, credit exposure) | Period/company filters; refresh; export snapshot | Skeleton on load; drill-through on every element; zero-data state per panel | KPIs 2-col; panels stack |
| T2 List | Full-width table + toolbar | Title + count + primary action button | Filter chips, saved views, table (T-§5.2), bulk action bar | New, export, bulk actions, print | Empty/loading/error states; optimistic filters | Columns collapse priority list |
| T3 Detail | Header card (identity, status badge, key fields) + tabbed body | Title, status pill, action cluster (Save/Submit/Cancel/Print per state) | Tabs: Detail / Lampiran / Riwayat / Terhubung (+Pajak where relevant) | State-transition actions, related-create (e.g., Delivery Note from SO) | Unsaved guard; submit confirm with validation summary; cancel requires reason | Tabs become accordions |
| T4 Create/Edit form | Sectioned form (2-col fields, section headers), right rail = summary (totals, status, links) | Breadcrumb + Save/Cancel | Sections per business flow; smart defaults from party/prices | Save, Save & New, Submit | Field-level validation; before-submit checklist (missing attachments, terms) | Single column |
| T5 Transaction console (SP/GRN/Pick/Opname) | Purpose-built page: header strip (party, status chips: credit ✓/✗, license ✓/⚠), fast item-entry grid (scan + typeahead + UOM + price), side panel: availability/FEFO/expiry/credit detail | Stepper (e.g., GRN: Data po → Terima → QC → Selesai) | Line grid with inline add; keyboard: Enter=new row, F2 lookup, Ctrl+S save | Per-step actions; final Submit writes native DocType | Row validation with cause column (stok kurang, ED lewat, harga bawah HNA); warnings block or warn per policy | Stacked panels; scan-first layout |
| T6 Approval | Split view: queue left (grouped by type/age), detail right | Queue title + SLA badges | Detail = read-only doc + history + financial impact card | Setujui / Tolak / Revisi (comment required on reject) | SLA aging color; delegate action for managers | Mobile: queue → detail navigation |
| T7 Report | Filter bar (persistent) + summary tiles + table/chart tabs | Report name + description + schedule button | Filters as chips; result table with column config; export CSV/XLSX/PDF | Save view, share URL, subscribe (email digest) | Long-run reports → prepared report pattern with progress | Chart-first on mobile |
| T8 Settings | Left nav (setting groups) + form right | Group title + description + save | Grouped fields with help text; danger zone separated | Save; test-connection actions where relevant | Change audit; destructive confirmations | Stack nav on top |

## 7. Interaction details

1. **Creating transactions.** Two paths: (a) from list/console "Buat" action opening T5 console with defaults (party, date, warehouse, price tier auto-filled); (b) from a source document (SO → Delivery Note) with line copying and residual-quantity prefill. AI/OCR SP upload (Digikes Surat Pesanan AI parity) is a post-MVP enhancement layered on the same console: upload photo → parsed draft lines → human verification grid (every line editable) → submit; the verification step is mandatory and audited.
2. **Editing & cancelling.** Draft: free edit. Submitted: cancel requires reason + manager permission; amend creates a new draft linked to the cancelled one (native). Cancel cascades are listed before confirm ("Membatalkan SJ membatalkan pembaruan status terkait").
3. **Tables: filtering & bulk actions.** Filter chips compose (party + status + period + ED window); saved views per role; bulk actions limited to safe operations (print, export, approve with threshold); destructive bulk actions prohibited.
4. **Approval flows.** Workflow states native; inbox (T6) groups by DocType with SLA aging; reject requires comment; approval power-checks (amount threshold) defined per workflow configuration, not code.
5. **Error display.** Field errors inline; row errors in a "Perlu perhatian" column on consoles; server errors in toast with expander; recurring error → link to "Cara memperbaiki" doc (ops wiki).
6. **Unsaved changes.** Beforeunload guard + in-app banner on custom consoles; autosave drafts for long forms (SP console persists draft every 30 s client-side until submit).
7. **Attachments & previews.** Lampiran tab: drag-drop, category tags (PO, BA, sertifikat, izin); preview modal for PDF/images; files on submittables locked at submit unless "allow on submit" tagged (e.g., signed BA).
8. **Transaction histories.** Riwayat timeline merges Version log + linked payments + status changes + tax events; filter by event type; every entry shows actor + timestamp.
9. **Related records.** Terhubung tab renders native connections (SO→DN→SI→Payment) as a chain diagram plus table; each node deep-links.
10. **KPI → record drill-down.** Every KPI card/chart element carries its filter context; clicking opens the filtered list (T2) with chips visible; from list to record; no dead-end analytics.

## 8. Acceptance measurement (how "90%" is evaluated)

Task-based UAT at P7 with representative users (order entry, GRN, delivery, collection, opname) and a scenario script per flow; measured proxies:

- Time-to-complete vs agreed benchmark per core task (e.g., SP 10 lines < 2 min without AI; GRN 5-batch receipt < 4 min; batch pick 10 items < 3 min).
- Error rate on first pass (validation catches), support-free completion rate ≥ 90% per flow.
- SUS-style questionnaire per role; qualitative comparison checklist per Digikes-documented capability (§1.3 rows) — each marked Met/Partial/Missing with evidence.
- Responsive spot-tests on 1366 px laptop, 8" tablet, 6" phone for the 5 core flows.

Target: ≥ 90% of checklist rows rated Met and time/error thresholds met. Result recorded in the UX acceptance report at P7 gate.

## 9. Open items

1. Walk through the seven existing Apotek THT screenshots with the owner's direct-use administrator and record which workflows they can substantiate. Treat unobserved Supplier/PBF-only screens and rules as targeted [V] items; do not make new PBF trial access a blanket prerequisite for validating the captured screens and shared patterns.
2. Exact Indonesian terminology glossary sign-off (owner + tax practitioner) before P2 prototype.
3. Decision on AI/OCR vendor for SP parsing (post-MVP scope) — evaluation criteria: on-prem vs cloud, cost, Indonesian handwriting accuracy.
4. Dark mode: supported by token architecture but not an MVP acceptance criterion.
