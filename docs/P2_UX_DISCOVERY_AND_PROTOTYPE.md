# P2 — UX Discovery and Prototype Execution Pack

Status: **TECHNICAL BASELINE PASS — static and Chromium interaction validation passed; business acceptance remains an explicit external gate**
Authority: [ROADMAP.md](../ROADMAP.md), Phase P2
Prototype: [Open the six-workflow prototype](../prototypes/p2/index.html)
Evidence baseline: [UX_FRONTEND_SPEC.md](UX_FRONTEND_SPEC.md), [SCREEN_INVENTORY.md](SCREEN_INVENTORY.md)

## 1. Purpose and boundary

This pack starts P2 in parallel with the still-open P1 CI proof. It is a product-design deliverable, not a production application and not evidence that Digikes Supplier/PBF behavior has been observed. The seven supplied Digikes captures are from an Apotek THT context and support only the shared shell and selected list/transaction patterns recorded in SCREEN_INVENTORY.md.

The prototype uses synthetic records and local browser interactions only. It is not connected to ERPNext, a database, Coretax, bank services or any external API. No operational transaction is saved or submitted.

## 2. Six required workflow prototypes

| Prototype | Primary actor | Core task | Required controls and visible states |
|---|---|---|---|
| GRN / penerimaan | Purchasing, warehouse, quality | Receive against PO; capture lot/expiry/serial; hold or release | PO/supplier context, line quantities, batch/expiry/serial, discrepancy, inspection, quarantine/release state |
| Sales order | Sales, sales manager | Create SP/SO, validate customer and commercial terms | Customer/site, qualification, credit exposure, price/discount approval, requested delivery, stock availability |
| FEFO pick | Warehouse | Allocate eligible lots and explain the recommendation | Earliest eligible expiry, remaining shelf life, available/reserved/held quantities, blocked lots, override reason |
| Receivable / collection | Finance, collector | Review AR aging, allocate receipt and follow up TTF | Outstanding, due date, aging bucket, payment allocation, proof/TTF status, mismatch queue |
| Tax document queue | Tax officer, approver | Validate tax identity/classification and prepare workflow-specific files | Tax period, source invoice, validation exceptions, XML/XLSX workflow label, review/approval and evidence-backed status |
| Equipment 360 | Service, sales, executive | Inspect serialized device lifecycle and service obligations | Serial, customer/site, warranty, installation, PM/calibration due, service timeline and documents |

## 3. Prototype behavior implemented

- Shared role-oriented navigation and search field.
- Switchable views for all six workflows.
- GRN line capture and inspection status interaction.
- Sales order customer/credit summary and line/discount summary.
- FEFO lot recommendation sorted by expiry; blocked/expired lots are visually ineligible.
- AR aging filters and a synthetic payment-allocation interaction.
- Tax queue validation states and a guarded “prepare export” demonstration that never claims Coretax submission.
- Equipment lifecycle timeline and due-status presentation.
- Responsive layouts for desktop/tablet/mobile widths.
- A static validator checks six-view coverage, navigation mapping, unique IDs, synthetic-data notice, offline boundary and JavaScript syntax; [P2 CI run #1](https://github.com/saintmi/lumivara-erp/actions/runs/49950676900) completed PASS.
- A Chromium test exercises navigation, FEFO ordering, AR filters, tax-export safety feedback, action feedback, mobile overflow and browser exceptions; [P2 CI run #11](https://github.com/saintmi/lumivara-erp/actions/runs/49952388127) completed PASS.
- Explicit prototype banner and synthetic-data notice.

## 4. What remains unverified

- Digikes Supplier/PBF account behavior, roles, field names, validation, approval transitions and desktop interaction details.
- Real Lumivara policy for customer qualification, credit thresholds, shelf-life requirements, tax document categories, collection/TTF lifecycle and service SLAs.
- Exact Frappe v16 capabilities and extension effort for each proposed screen.
- Accessibility, keyboard-only use, real-device behavior and task completion time.
- Finance/tax calculations and official Coretax file structures. These are not modeled as authoritative values in this prototype.

Do not silently convert an illustrative field or status into a business requirement. Validate it with the owner and process users.

## 5. Review checklist

- [ ] Owner confirms the six workflow boundaries and terminology.
- [ ] Sales, purchasing, warehouse, finance, tax and service users review their relevant prototype.
- [ ] Record task completion, errors, missing fields, exceptions and role restrictions.
- [ ] Obtain legitimate Digikes Supplier/PBF evidence or mark each unknown explicitly.
- [ ] Compare Desk-native forms/lists against custom Frappe pages for each task.
- [ ] Record accessibility and responsive defects.
- [ ] Update SCREEN_INVENTORY.md with evidence class and source for every accepted observation.
- [ ] Ratify ADR-001 only after measured comparison; do not choose a separate SPA by preference alone.

## 6. Decision rule

Keep the hybrid Desk-first approach as the default hypothesis. Use native Desk for standard records, lists, forms, reports, attachments and permissions where task tests pass. Use custom Frappe pages only for high-frequency/domain-specific consoles where a prototype demonstrates a material usability gain. A separate SPA requires measured evidence that the hybrid cannot satisfy agreed task, performance or accessibility criteria, plus an ADR and maintenance-cost comparison.

## 7. P1/P2 parallel execution boundary

P1 remains an independent hard gate. P2 prototype work must not modify the P1 CI workflow, test harness or pinned dependencies while the current P1 run is active. No P2 prototype result can be used to declare P1 complete, and no P1 CI result alone can ratify the frontend architecture.


## 8.1 Automated browser acceptance evidence

[P2 CI run #11](https://github.com/saintmi/lumivara-erp/actions/runs/49952388127) completed PASS. Chromium exercised all six navigation destinations, FEFO row ordering and blocked-lot visibility, AR aging filters, the explicit non-submission Coretax export message, simulated action feedback, mobile viewport width and browser page errors. This is technical prototype QA on synthetic data. It does not constitute task-based approval by Lumivara process users or verify Digikes Supplier/PBF behavior.

## 8.2 Remaining owner acceptance gate

- [ ] Owner/process users review the six workflows and approve field names, states, role boundaries, exception handling and outputs.
- [ ] Provide Digikes Supplier/PBF trial access or equivalent recordings for distributor-specific benchmark evidence.
- [ ] Resolve every [V] item or explicitly defer it with an owner and target phase.
- [x] Confirm the hybrid Desk-first ADR-001 technical baseline; owner/process-user ratification remains pending.
