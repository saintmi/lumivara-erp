# Lumivara ERP — ERPNext Fit-Gap Analysis

Last updated: 2026-12-17 · Status: Evidence-based candidate matrix; re-verify on installed stack during P1. Phase ownership is governed by ROADMAP.md.

Method: native platform capabilities are candidate findings from Frappe/ERPNext v16 sources and release notes; the clean-core P1 CI run #24 verifies installation, smoke assertions and selected procure-to-pay/order-to-cash regression modules. EIL is examined only as optional reference code, not a runtime dependency. Indonesian tax workflows require current official DJP source and practitioner-reviewed fixtures before any production claim. Each row classifies the capability as **NATIVE** (works out of the box), **CONFIGURATION** (achievable by setup: templates, workflows, permissions, fixtures), **CUSTOM** (Lumivara app code), **INTEGRATION** (external system), or **GAP** (unsupported/unresolved). Evidence cites the inspected artifact. Where a claim could not be verified from source, it says so and is queued for the P1 PoC.

Candidate source baseline remains subject to exact pin ratification. P1 clean-core run #24 (49913521653) passed the recorded CI steps; this is not proof of every accounting, tax, EIL or production scenario.

Legend: Phase = roadmap phase that owns the row; authoritative phase definitions are in ROADMAP.md. Must/Should/Nice = requirement criticality.

---

## 1. Selling and CRM

| # | Requirement | ERPNext module/DocType | Native capability | Classification | Gap | Implementation | Phase / Priority | Evidence |
|---|---|---|---|---|---|---|---|---|
| S1 | Leads & opportunities for institutional customers | CRM: Lead, Opportunity, Contract | Full lead→opportunity→quotation flow, status tracking, campaign links | NATIVE | — | Configure lead sources/territories; institution fields on Customer | P1 / Must | ERPNext CRM module (Lead, Opportunity, Contract DocTypes); v16.63 CRM fixes |
| S2 | Customers incl. hospitals, clinics, labs, government institutions | Selling: Customer (+ Customer Group, Territory) | Customer master with groups/territories, multiple contacts & addresses, credit limits, defaults | CONFIGURATION | Institution-specific attributes (facility class, license documents) not modeled | Custom fields + `Customer Qualification` DocType (lumivara.distribution) | P3 / Must | Customer DocType; credit-limit validation in accounts controller; Digikes parity feature list |
| S3 | Customer-specific price lists & tiered pricing | Selling/Stock: Price List, Item Price, Pricing Rules | Multiple price lists per currency/validity; pricing rules with discounts/conditions | NATIVE | Tier selection UX (hospital/clinic/retail price tiers) | Price List per tier + pricing rules; tier default from Customer custom field | P3 / Must | Price List/Pricing Rule DocTypes; Digikes "Multi Harga" documented feature |
| S4 | Credit limits with order blocking + manager override | Accounts/Selling: Customer.credit_limits, Accounts Settings | Native credit-limit check on Sales Order/Invoice; bypass by role | NATIVE | Warning dialog with license-status context for medical customers | Hook to augment the native block with qualification warnings (Digikes parity) | P3 / Must | Customer credit limit fields + v16 credit-limit validation; Digikes "Automatic Credit Limit Management" |
| S5 | Quotations → Sales Orders → Delivery Notes → Sales Invoices → Credit Notes | Selling: Quotation, Sales Order, Delivery Note, Sales Invoice; return flags | Full quote-to-cash chain with status rollups, partially delivered/billed tracking, returns | NATIVE | — | Configure naming series (e.g., SP/DO/FPN), print formats (Surat Pesanan/Surat Jalan/Faktur), workflows | P1 / Must | Core Selling DocTypes; v16.63 Selling fixes (quotation→SO over-delivery rules) |
| S6 | Discounts and margin control | Selling: discount fields, Pricing Rules | Item/row/total discounts, margin fields, approval by workflow | CONFIGURATION | Approval thresholds not enforced natively | Workflow states (e.g., >10% needs Sales Manager) + notification | P3 / Must | Pricing Rule and discount fields; Workflow engine |
| S7 | Salesperson commissions | Selling: Sales Person, Sales Partner, contribution % | Sales Person tree, contribution % on transactions, commission reporting | NATIVE | Commission settlement & payout tracking | Config + optional custom settlement report | P4 / Nice | Sales Person/Partner DocTypes |
| S8 | Tender/project sales (hospital tenders, contract deliveries) | Selling: Sales Order (type), Projects: Project | Order types + project accounting linkage | CONFIGURATION | Tender-specific fields (tender no., contract, period) missing | Custom fields on SO/Quotation + Project per tender; delivery schedule via SO rows | P3 / Should | SO order types; Project DocType |
| S9 | Delivery route/trip management | — | No native trip planning | GAP | Route optimization, trip manifests | Out of scope; optional later app (address geo + grouping) | Nice / Not planned for MVP | No trip/route DocType in ERPNext v16 |
| S10 | Customer statements & dunning | Accounts: AR reports, Email templates | Accounts Receivable summary, customer balance detail, statement print | NATIVE | Scheduled dunning letters | Notifications + report subscriptions | P4 / Should | AR reports module; Email/Notification framework |

## 2. Buying

| # | Requirement | ERPNext module/DocType | Native capability | Classification | Gap | Implementation | Phase / Priority | Evidence |
|---|---|---|---|---|---|---|---|---|
| B1 | Purchase requests with approval | Buying: Material Request (+ Workflow) | MR types (Purchase/Transfer), approval via Workflow, auto-creation from reorder | NATIVE | — | Configure workflow + naming (PPB) | P1 / Must | Material Request DocType; Workflow engine |
| B2 | Supplier quotations & comparison | Buying: Request for Quotation, Supplier Quotation | RFQ to multiple suppliers; SQ compare reports | NATIVE | — | — | P1 / Must | RFQ/SQ DocTypes |
| B3 | Purchase orders with terms | Buying: Purchase Order | Full PO with taxes, payment terms, blanket orders, updates | NATIVE | — | Principal/brand linkage custom fields | P1 / Must | PO DocType; v16.63 Buying fixes |
| B4 | Goods receipt with quality check, batch/serial capture, rejected qty | Buying/Stock: Purchase Receipt, Quality Inspection, Serial and Batch Bundle | PR with accepted/rejected qty per row; QI templates; serial/batch capture at receipt; rejected-warehouse routing | NATIVE | GRN console UX for fast batch/expiry entry | Custom page wrapper over PR (ux_shell) + QI templates (QA per batch supported in v16) | P1 / Must | PR fields incl. rejected warehouse; v16.63: "Internal Purchase Receipt records can split batches…"; batch-specific QI fix |
| B5 | Purchase invoices (input tax capture) | Buying/Accounts: Purchase Invoice | PI with taxes, expense booking (v16 Purchase Expense Booking), input-tax accounts | NATIVE + LUMIVARA EXTENSION | Indonesian tax identities, document references and tax classification must be linked without mandatory EIL fields on core Purchase Invoice | Use native PI/tax accounts; attach optional Lumivara Tax Transaction/Tax Register records and validate input-tax file mapping | P4/P5 / Must | v16.63 Accounts notes; EIL v1.4.0 fields are optional reference only, not adopted as a dependency |
| B6 | Supplier returns / debit notes | Buying/Stock: PR/PI return flags, Stock Entry | Return against receipt/invoice with stock movement + debit note | NATIVE | — | Configure return print formats | P3 / Must | Return flags on transactions; v16.63 return-rate fixes |
| B7 | Supplier payments & allocation | Accounts: Payment Entry | Payments, advances, multi-invoice allocation, withholding deduction | NATIVE | — | Configure payment terms (e.g., 30/60 days), bank templates | P4 / Must | Payment Entry DocType |

## 3. Inventory and warehouse

| # | Requirement | ERPNext module/DocType | Native capability | Classification | Gap | Implementation | Phase / Priority | Evidence |
|---|---|---|---|---|---|---|---|---|
| I1 | Multi-warehouse hierarchy | Stock: Warehouse | Tree warehouses, company-scoped, group warehouses | NATIVE | — | Model: principal warehouse, per-site stock, quarantine, damage, transit | P1 / Must | Warehouse DocType |
| I2 | Batch/lot tracking with mfg & expiry dates | Stock: Batch (has_batch_no items), Serial and Batch Bundle | Batch master with `expiry_date`, per-batch balances, batch-wise ledgers | NATIVE | — | Enable batch tracking on consumable items; batch creation policy at receipt | P1 / Must | Batch DocType (`expiry_date`); v16.63 batch form expiry handling |
| I3 | Serial number tracking | Stock: Serial No, Serial and Batch Bundle | Serial creation at receipt, status (Active/Delivered/Expired), warranty fields, list filters | NATIVE | — | Enable serial tracking on equipment items | P1 / Must | `erpnext/stock/doctype/serial_no/serial_no.json` (warranty_expiry_date), list filters `serial_no_delivered`, `serial_no_warranty_expiring` |
| I4 | FEFO picking (earliest expiry first) | Stock: Pick List | Pick List auto-suggests item locations (warehouse/batch/serial); "Pick Manually" allows override; **no expiry-based auto strategy** | CUSTOM | Auto-pick does not sort batches by earliest expiry | Custom FEFO allocator in lumivara (orders Pick List locations & delivery batch selection by `expiry_date`), validated in P1 spike | P3 / Must | `pick_list.json` — no FIFO/LIFO/expiry field; only `pick_manually`/`get_item_locations`; FEFO appears solely in `erpnext/stock/doctype/batch/test_batch.py` |
| I5 | Expiry alerts & expired-stock handling | Stock: Batch; Reports | Expired batches auto-flagged; batch form hides moves for expired; Stock Entry can move expired batch for disposal | NATIVE + CUSTOM | No scheduled alerting | Scheduler job: daily expiry report + notification (lumivara); disposal workflow via Stock Entry to damage/expired warehouse | P3 / Must | v16.63: "Batch form … hides 'Move' for disabled batches and 'Split' for disabled or expired batches; Stock Entry can select serials from an expired batch when moving it" |
| I6 | Stock transfers & transit | Stock: Stock Entry (Material Transfer) | Multi-warehouse transfers with transit warehouses | NATIVE | — | — | P1 / Must | Stock Entry purposes |
| I7 | Stock opname (physical count) | Stock: Stock Reconciliation | Reconciliation posts qty/value adjustments with ledger | NATIVE | Per-batch reconciliation UX (Digikes documents batch-wise opname) | Custom opname page pre-filling current batch balances (ux_shell) | P3 / Should | Stock Reconciliation DocType; Digikes PBAK feature list |
| I8 | Quarantine management | Stock: Warehouse + Quality Inspection | Rejected/quarantine warehouses; QI hold before acceptance | CONFIGURATION | Hold must block consumption | `Stock Hold` DocType + validation hook blocking stock movements on held batch/item | P3 / Must | Rejected-warehouse fields in transactions; QI DocType |
| I9 | Recall traceability & recall case | Stock: **Serial & Batch Traceability report (v16)** | Backward/forward tracing in one report | NATIVE + CUSTOM | No recall workflow object | `Recall Case` DocType computing scope via traceability logic + customer notification list (lumivara) | P3 / Must | v16 features page "Serial and Batch Traceability Report"; `erpnext/stock/report/serial_no_and_batch_traceability/` |
| I10 | Damaged/expired stock & write-off | Stock: Stock Entry (Material Issue), impairment | Write-off via stock entries + expense accounts | CONFIGURATION | Approval + valuation review | Workflow on Stock Entry (Material Issue) + reason mandatory | P3 / Must | Stock Entry purposes |
| I11 | Reorder management | Stock: Item reorder table, Auto Material Request | Min/order qty per warehouse → auto MR | NATIVE | — | Configure reorder levels per consumable | P3 / Should | Reorder features; auto MR creation |
| I12 | Stock valuation (FIFO/moving avg) & ageing | Stock: valuation engine, Stock Ageing report | FIFO/moving-average valuation, ageing & balance reports | NATIVE | — | Choose method per policy (FIFO default for distribution) | P4 / Must | Valuation docs; v16.63 ageing report perf fixes |
| I13 | UOM conversion & packaging hierarchy (box→strip→pcs) | Stock: UOM, UOM Conversion Factor, item UOM conversions | Item-level UOM conversions; sales/purchase in any UOM | NATIVE | — | Configure conversions per item; enforce no-fraction units where needed | P1 / Must | UOM conversion fields on Item |
| I14 | Barcode scanning | Stock: Pick List scan fields, POS-style scanning | Barcode scan fields on Pick List/receipts; scan mode | NATIVE | Label printing for internal barcodes | Print formats with barcode (Jinja) + scanner UX in custom consoles | P3 / Should | `pick_list.json` scan_barcode/scan_mode fields |

## 4. Medical equipment and service

| # | Requirement | ERPNext module/DocType | Native capability | Classification | Gap | Implementation | Phase / Priority | Evidence |
|---|---|---|---|---|---|---|---|---|
| E1 | Equipment identity & installed base | Stock: Serial No | Serial status, customer on delivery, warranty fields | NATIVE + CUSTOM | No installed-base registry (site location, commissioning, AMC status) | `Equipment Registry` (1:1 Serial No) | P6 / Must | serial_no.json fields; Serial No delivered filter |
| E2 | Supplier→customer serial traceability | Stock: Serial No + v16 traceability report | Serial provenance via ledger entries; traceability report backward/forward | NATIVE | — | Expose report in equipment workspace | P1 / Must | Traceability report (v16); serial ledger |
| E3 | Installation & commissioning | Support: Installation Note | Native Installation Note records installation per customer/serial | NATIVE + CUSTOM | Qualification/test results & commissioning checklist missing | `Installation & Commissioning Record` linking Installation Note; checklist child table | P6 / Must | Installation Note DocType; v16.63 fix fetching customer details on Installation Note |
| E4 | Handover / acceptance documents (BA Serah Terima) | — | Not native | CUSTOM | Acceptance doc lifecycle (sent/signed) | `Equipment Acceptance` DocType + print format | P6 / Must | No acceptance DocType in ERPNext |
| E5 | Warranty registration & claims | Stock: Serial No (warranty fields), Support: Warranty Claim | Warranty period/expiry on serial; Warranty Claim DocType with resolution | NATIVE + CUSTOM | Claim → service-visit linkage | Extend Warranty Claim with equipment/customer workflow; auto warranty from serial dates | P6 / Must | `warranty_claim.json`/`.py`; serial warranty fields |
| E6 | Preventive maintenance scheduling | Support: Maintenance Schedule, Maintenance Visit | Schedule visits per item/customer; generate visits; Asset Maintenance for asset-level PM | NATIVE | PM templates per equipment class | Maintenance Schedule driven by Item custom field (interval) | P6 / Must | Maintenance Schedule/Visit DocTypes; Asset Maintenance (v16.63 note) |
| E7 | Service visits & reports | Support: Maintenance Visit | Visit with items/services, completion status, billing basis | NATIVE | Mobile-friendly execution view | Custom visit execution page (ux_shell) | P6 / Must | Maintenance Visit DocType |
| E8 | Spare parts consumption in service | Support: Maintenance Visit items; Stock: Stock Entry | Parts consumption via delivery/stock entry | NATIVE | Direct consumption from visit without full delivery flow | Hook: create Stock Entry (Material Issue) from visit | P6 / Must | Maintenance Visit items table |
| E9 | Calibration schedules & certificates | — | Not native | CUSTOM | — | `Calibration Record` (certificate, standard, result, next due) + due alerts | P6 / Must | No calibration DocType in ERPNext |
| E10 | Service contracts / AMC | — | Not native as contract object | CUSTOM | — | `Service Contract` (coverage, SLA, billing schedule → Subscription/Sales Invoice) | P6 / Must | No AMC DocType in ERPNext |
| E11 | Service costing | Projects: Timesheet; Accounts: cost centers | Timesheets cost to projects | NATIVE + CUSTOM | No per-visit cost rollup (parts + labor + travel) | Service costing report aggregating visit items, timesheets, linked Stock Entries | P6 / Should | Timesheet DocType; costing report custom |
| E12 | Complete equipment service history | — | No unified timeline | CUSTOM | — | Equipment 360 page: timeline of receipts, delivery, install, visits, claims, calibrations (link query) | P6 / Must | Aggregation page custom |

## 5. Finance and accounting

| # | Requirement | ERPNext module/DocType | Native capability | Classification | Gap | Implementation | Phase / Priority | Evidence |
|---|---|---|---|---|---|---|---|---|
| F1 | Chart of accounts & GL | Accounts: Account, GL Entry | Full double-entry GL, COA import, account trees | NATIVE | — | Import Indonesian-format COA (PSAK-aligned) | P4 / Must | Account/GL Entry DocTypes |
| F2 | AR/AP ledgers & aging | Accounts: Sales/Purchase Invoice, AR/AP reports | Aging reports (standard + v16 dimension-wise balances), party ledgers | NATIVE | — | Configure aging buckets 0-30/31-60/61-90/90+ | P4 / Must | AR/AP aging reports; v16.63 notes |
| F3 | Cash & bank, payments | Accounts: Payment Entry, Bank Account | Cash/bank accounts, payment entries, advances | NATIVE | — | — | P4 / Must | Payment Entry |
| F4 | Bank reconciliation | Accounts: Bank Transaction, Bank Reconciliation Tool | Statement import → match → clearance; unreconcile support | NATIVE | Bank-specific statement formats | Import mappings per bank (CSV/MT940) | P4 / Must | Bank Transaction + BRT; v16.63 BRT fixes |
| F5 | Journal entries, period closing | Accounts: Journal Entry, Period Closing Voucher | Manual/recurring JEs, period closing | NATIVE | — | — | P4 / Must | JE/PCV DocTypes |
| F6 | Fixed assets & depreciation | Assets: Asset, Asset Depreciation Schedule, Asset Repair | Depreciation schedules, repairs, capitalization | NATIVE | — | Asset categories for medical equipment | P4 / Should | Asset DocTypes; v16.63 asset fixes |
| F7 | Cost centers, profit centers, projects, dimensions | Accounts: Cost Center, Accounting Dimension; Projects | Dimensions on all transactions; project profitability | NATIVE | — | Dimensions: Branch (NITKU-aligned), Business Line | P4 / Must | Accounting Dimensions |
| F8 | Budgeting & control | Accounts: Budget | Budget vs actual with control actions (stop/warn) | NATIVE | — | — | P4 / Nice | Budget DocType; v16.63 budget control fix |
| F9 | Financial statements | Accounts: P&L, Balance Sheet, Cash Flow | Native statements; **v16 Financial Report Templates** for custom/local-format statements | NATIVE | Indonesian statement presentation | Financial Report Template configured to PSAK presentation | P4 / Must | v16 features page "Custom Financial Report"; v16.63 statement access fixes |
| F10 | Consolidated trial balance (multi-company) | Accounts: reports | v16 consolidated TB | NATIVE | — | Only if multi-company adopted | P4 / Nice | v16 features page |
| F11 | Automatic closing stock posting | Accounts/Stock | v16 automatic closing stock posting | NATIVE | — | Enable for periodic reconciliation | P4 / Should | v16 features page |
| F12 | Multi-currency (imports from principals) | Accounts: currency, exchange rates | Multi-currency invoices, KMK-based manual rates | NATIVE | KMK rate automation | Scheduled KMK rate updater (custom) or manual entry policy | P4 / Should | Currency/exchange-rate engine |

## 6. Indonesian tax — Lumivara-owned implementation

| # | Requirement | Native ERPNext capability / source | Classification | Gap / risk | Lumivara implementation | Phase / Priority | Evidence gate |
|---|---|---|---|---|---|---|---|
| T1 | NPWP/NIK/passport and NITKU identities | ERPNext Customer/Company/Branch plus optional custom fields | CONFIGURATION + CUSTOM | EIL fields exist, but some tax-only fields are mandatory and affect standard records | Own Tax Profile linked to Company/Branch/Customer; no mandatory tax-only fields on unrelated workflows | P5 / Must | Tax identity matrix, permission tests, incomplete-data negative tests |
| T2 | Effective-dated PPN rules and tax bases | ERPNext Sales/Purchase Taxes and Charges templates and tax accounts | CONFIGURATION + CUSTOM | Indonesian rates, DPP rules, exceptions and effective dates require current official validation | Lumivara Tax Rule Version + approved templates; store rule version and reproducible calculation snapshot | P5 / Must | Official legal source and tax-practitioner golden cases |
| T3 | Coretax transaction codes and reference master data | ERPNext generic masters; EIL has Coretax reference DocTypes | CUSTOM | Reference values can change; EIL dataset provenance/freshness must be verified | Lumivara-owned versioned reference registry with source, effective date and update audit | P5 / Must | Current DJP source, schema/fixture tests |
| T4 | e-Faktur output XML | No native Indonesian exporter in ERPNext core; EIL has a Sales Invoice XML exporter | CUSTOM | EIL mapping, field assumptions and generated XML have not been independently validated against current official schema | Implement or adapt Lumivara XML adapter only after official schema and golden fixtures; manual Coretax upload/import | P5 / Must | XSD/schema validation, official sample and practitioner review |
| T5 | Coretax result/status import | Generic file attachment/import tools; EIL has an Excel importer | CUSTOM | EIL importer directly updates Sales Invoice fields and needs idempotency, permissions and transaction-safety review | Registered result-file adapter; import into staging/result records, validate all rows, then controlled apply/reconciliation | P5 / Must | Sanitized official result fixture, idempotency and rollback tests |
| T6 | Replacement, cancellation, returns and corrections | ERPNext return/credit-note lifecycle | PARTIAL + CUSTOM | Mapping to Coretax lifecycle codes and sequencing requires official rule review | Tax document lifecycle registry linked to source invoice/return/correction lineage | P5 / Must | Official procedure and scenario-based review |
| T7 | PPh withholding calculation and accounting | ERPNext Tax Withholding Category and GL posting | CONFIGURATION + CUSTOM | Generic withholding is not proof of Indonesia-specific rates, bases, timing or document compliance | Configure native withholding and add Lumivara effective-dated rules/registers | P5 / Must | Official rules, practitioner-approved payer/recipient scenarios |
| T8 | e-Bupot / PPh file preparation | No verified complete DJP-format exporter in ERPNext core or EIL evidence reviewed | GAP → CUSTOM | Exact current file workflow/schema and lifecycle not yet verified | Start with validated data preparation; add file exporter only after official format and fixtures are obtained | P5 / Must | Current official template/schema and golden files |
| T9 | Coretax API / automatic submission | No verified public official API in the project evidence | OUT OF SCOPE | Do not automate portal login or infer acceptance | User performs final Coretax import/upload, authorization and submission manually | P5 / Decision | Owner-confirmed no-API decision |
| T10 | Tax-to-GL reconciliation | ERPNext GL and standard financial reports | NATIVE + CUSTOM | Native GL does not itself provide all statutory tax reconciliation views | Lumivara tax register, reconciliation report and period-close gate | P5 / Must | Tax register-to-GL golden reconciliations |
| T11 | Tax audit evidence | Frappe Version/Access Log and ERPNext document links | NATIVE + CUSTOM | Need immutable export lineage, rule versions and evidence-backed status | Lumivara export runs, file hashes, actor/time, manual-upload attestation and result evidence | P5 / Must | Audit event and permission tests |
| T12 | Coretax file format per workflow | DJP documents may prescribe XML, Excel/converter or manual entry depending on workflow | CUSTOM | Excel must not be treated as universal | Format registry per workflow with official source, schema/template version, checksum and manual procedure | P5 / Must | Official source and schema/template fixtures |

### 6.1 EIL optional-source audit — initial evidence

Repository inspected: [agile-technica/erpnext-indonesia-localization](https://github.com/agile-technica/erpnext-indonesia-localization), commit `4c5273d14370920f3517fa75780fa497a0787c02`.

Verified observations:
- EIL manifest declares AGPL-3.0.
- Its fixture file `erpnext_indonesia_localization/fixtures/custom_field.json` defines Branch field `branchs_nitku` with `reqd: 1`. This matches the observed behavior that a standard ERPNext Branch fixture without NITKU can fail.
- EIL `hooks.py` registers document events on Sales Invoice (before_cancel, before_save and validate), JavaScript handlers for Sales Invoice/Customer/Item/Company, and an after_install setup function.
- EIL's documented Coretax XML Exporter selects submitted Sales Invoices and maps company/customer tax identity, transaction codes, goods/services, UOM, tax bases, VAT and luxury tax data into XML.
- EIL's Coretax Importer reads an XLSX result file and writes faktur date/number/status directly to Sales Invoice records.
- These observations establish implementation scope and integration surfaces, not correctness, official-schema compliance, security or production readiness.

Initial risk assessment:
1. **Core workflow coupling:** mandatory NITKU field on Branch changes the validity of a core ERPNext master record.
2. **Tax data on core DocTypes:** EIL adds many tax fields directly to Customer, Company, Item, UOM, Sales Invoice and tax templates; each field's requiredness, lifecycle and permissions need review.
3. **Direct mutation on import:** importer writes Sales Invoice status fields after row iteration; atomicity, rollback behavior, duplicate handling, user permissions and immutable evidence need independent tests.
4. **Exporter mapping risk:** mapping uses multiple Customer/Company/Invoice/Item fields and template-tax assumptions; all mappings need current official XML schema validation and golden examples.
5. **License obligations:** AGPL-3.0 must be assessed before copying/adapting or distributing derivative code.
6. **Test isolation:** the previously recorded EIL test suite pollutes Python module state by replacing Frappe modules with MagicMock; it must remain isolated from ERPNext's test discovery.

Disposition: do not install EIL in the clean-core platform CI or make it a required production dependency. Use it as a source of testable ideas only; implement Lumivara-owned equivalents where justified by official requirements and validated fixtures.

---
## 7. Workflow, permissions, audit, platform

| # | Requirement | Capability | Classification | Gap | Implementation | Phase / Priority | Evidence |
|---|---|---|---|---|---|---|---|
| W1 | Approval workflows (sales/purchase/service) | Frappe Workflow (states, transitions, roles), notifications | NATIVE | — | Define workflows per DocType with monetary thresholds | P3 / Must | Workflow engine in Frappe core |
| W2 | Role-based permissions & data scoping | Roles, Role Profiles, User Permission, permission query | NATIVE | — | Role matrix in IMPLEMENTATION_PLAN | P3 / Must | Frappe permission system |
| W3 | Audit trail of changes | Version tracking on all business DocTypes; Access Log | NATIVE | — | Enable on all submittables; Access Log for reports | P3 / Must | Frappe Version/Access Log |
| W4 | Indonesian UI language | Frappe translations (id) | Translation packs exist; coverage varies per DocType | CONFIGURATION | Partial/inconsistent translations | Language audit + custom translation overrides in lumivara | P2 / Should | Frappe i18n framework |
| W5 | Notifications & email digests | Notification DocType, email accounts | NATIVE | — | Configure expiry/credit/license/calibration notifications | P3 / Must | Notification framework |
| W6 | Dashboards with drill-down | Frappe Dashboard Chart, Number Cards, custom pages | NATIVE + CUSTOM | Cross-KPI drill to filtered lists needs glue | lumivara dashboards with chart→list links | P3 / Must | Dashboard framework; custom pages |
| W7 | Global search | Frappe awesome bar (global search) | NATIVE | — | Configure search indexes for key DocTypes | P2 / Must | Global Search in Frappe core |
| W8 | Report builder / saved views | Query/Script reports, list saved filters | NATIVE | — | Role-scoped report library | P2 / Must | Report framework |

## 8. Frontend/UX enablers

| # | Requirement | Capability | Classification | Gap | Implementation | Phase / Priority | Evidence |
|---|---|---|---|---|---|---|---|
| U1 | Branded shell (sidebar, header, notifications) | Frappe Desk workspace system + theme variables | NATIVE | Desk branding is generic | lumivara.ux_shell: workspaces, theme tokens, custom logo/typography | P2 / Must | Frappe Desk/workspace system (v16 Desk features in release notes) |
| U2 | High-frequency transaction consoles (SP entry, GRN, FEFO pick) | Custom Frappe pages + frappe-ui components over REST/RPC | CUSTOM | No fast-entry consoles native | ux_shell pages (see SCREEN_INVENTORY) | P3 / Must | Custom pages pattern in Frappe apps |
| U3 | Responsive/mobile access | Desk responsive behavior (v16 improvements), web pages | NATIVE + CUSTOM | Console-level responsiveness must be designed | Mobile layout specs in UX_FRONTEND_SPEC | P2 / Must | v16 Desk responsive fixes in release notes |
| U4 | Column-level list customization | v16 list column menus (sort/filter/group/hide/reorder), keyboard nav | NATIVE | — | Train users; preconfigure default columns | P2 / Should | Frappe v16.66 release notes (Desk features) |
| U5 | Print formats (Surat Jalan, faktur, BA, sertifikat) | Print Format builder + Jinja + barcodes | NATIVE | Indonesian-format docs need templates | Custom print formats in lumivara | P3 / Must | Print framework; v16 print fixes |

## 9. Verified native capabilities Lumivara must expose (not rebuild)

1. Quote-to-cash and procure-to-pay chains with status rollups (Selling/Buying).
2. Serial/batch ledgers, Serial and Batch Bundle, traceability report (Stock).
3. Maintenance Schedule/Visit, Installation Note, Warranty Claim, Issue (Support/Maintenance).
4. Full GL, AR/AP, payments, bank reconciliation, assets, budgets, dimensions, financial statements + v16 Financial Report Templates (Accounts).
5. Workflow engine, permission system, Version/Access Log audit (Frappe core).
6. EIL Coretax XML export/import with reference master data and NITKU fields (Indonesia localization).

## 10. Known limitations carried into the plan

1. **FEFO is not native** — custom allocator required (ADR-003).
2. **AMC/service contracts, calibration, equipment registry, acceptance docs are not native** — custom DocTypes.
3. **e-Bupot (PPh) generation is unsupported** in both ERPNext and EIL — export/manual workflow baseline.
4. **Coretax submission is a portal operation** — ERP produces/imports files; submission success is only provable via the portal (no compliance claims).
5. **Replacement/cancellation faktur mapping requires P5 validation** with a tax practitioner against Coretax rules.
6. Indonesian UI translation coverage varies — audit and override needed.
7. No native trip/route planning for deliveries — out of MVP scope.

Every row above will be re-verified against the installed pinned stack during P1 and the table will be stamped with PoC evidence (test names/screenshots) before the P1 exit gate.


## 11. Architecture and verification update — 2026-12-17

- Owner-confirmed: ERPNext is the operational ERP for commercial and inventory execution. Odoo is selected as the sole accounting/tax platform and GL/AR/AP system of record. ERPNext native accounting/GL behavior must be controlled to prevent a parallel ledger; see ADR-007 and the P4 integration gate.
- P1 clean-core CI run #24 (49913521653) passed. Verified scope: pinned Frappe bench initialization, ERPNext install, P1 smoke assertions, test dependency install, and selected procure-to-pay/order-to-cash regression modules. This does not close P1 by itself.
- Finance rows F1–F12 remain classified as native/configuration candidates. P4 must prove actual Lumivara accounting behavior with golden scenarios for purchases, sales, discounts, landed costs, returns, stock valuation, payments, tax postings, multi-branch dimensions and period close.
- EIL is optional reference only. The audit findings in §6.1 are source-level observations at a specific commit, not a full security or correctness audit.
- All tax file format claims remain workflow-specific and require current official DJP source/schema/template fixtures. Do not assume Excel is universal or that XML generation equals tax document acceptance.
