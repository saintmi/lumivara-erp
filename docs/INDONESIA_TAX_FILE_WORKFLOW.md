# Lumivara — Indonesia Finance, Tax and Coretax File Workflow

Last updated: 2026-12-17  
Status: **Architecture/specification baseline — implementation gated by official DJP schemas/templates, golden fixtures and practitioner review**  
Authority: [ROADMAP.md](../ROADMAP.md) · [ARCHITECTURE.md](ARCHITECTURE.md)

## 1. Owner-confirmed operating decisions

- Odoo is the selected accounting and Indonesian tax platform and sole GL/AR/AP system of record.
- ERPNext remains the operational source for commercial documents, stock, batch/serial and delivery events.
- Lumivara owns ERPNext↔Odoo source mapping, idempotent integration, reconciliation, exception handling and audit evidence.
- No DJP/Coretax API, automated browser upload, stored Coretax credentials or hidden submission mechanism is in scope.
- Coretax exchange is file-based, but **there is no assumption that every tax workflow uses Excel**. The official file format must be established separately for each workflow and tax document type.

Possible workflow-specific mechanisms include:
1. XML import where the current Coretax procedure publishes an XML schema/template.
2. Official Excel workbook and/or DJP-provided converter where the procedure prescribes that route.
3. Other file formats only where a current official DJP source explicitly documents them.
4. Manual entry in Coretax where no supported file-import route is established.

The authorized user completes final import/upload, validation, signing/authorization and submission steps in Coretax as required. Generating a file is never proof of upload, submission, acceptance or approval.

## 2. System boundaries and source of truth

- ERPNext owns operational customers, suppliers, items, sales/purchase execution documents, stock, batches/serials and delivery events.
- Odoo owns accounting documents, GL, AR/AP, payments, bank reconciliation, tax calculations/registers and statutory accounting/tax reporting.
- Lumivara integration owns event mapping, external IDs, idempotency, retry/replay, correction/cancellation lineage, reconciliation and evidence. No transaction may be posted to both ledgers.
- Tax calculations and reporting are separate projections of a business event; they must not silently create or rewrite GL postings.
- Tax adjustments that affect accounting require explicit, approved accounting documents/journals.
- Odoo is the only live AR/AP and GL ledger; ERPNext accounting-posting behavior must be controlled so duplicate postings cannot occur.
- EIL is optional reference code only and must not be installed as a prerequisite for clean-core platform CI. Any reuse requires source, license, dependency, hook, DocType, permission, migration/uninstall and behavior review.
- All critical calculation and validation runs server-side. Client-side checks are usability aids only.

## 3. Finance Policy and Tax Engine model

Every calculation/posting decision must be reproducible and attributable.

Minimum persisted context:
- Source document type/name and immutable source snapshot or version reference.
- Company, branch and tax identity context.
- Accounting date, tax event date, tax period and relevant effective date.
- Policy/rule identifier and version.
- Tax category, rate, DPP/tax base, discount allocation, charges and rounding method.
- Calculated output and GL account mapping.
- Actor/system process, timestamp, validation outcome and override reason where applicable.

Tax-specific fields must be optional or stored in linked Lumivara records so they do not break unrelated standard ERPNext transactions. Avoid invasive changes to core DocTypes.

Suggested owned records (final schema subject to fit-gap and prototype):
- Tax Profile (company/branch identity and tax registration context).
- Tax Rule Version (effective-dated rule and source citation).
- Tax Transaction Classification (source document/line mapping).
- Tax Calculation Snapshot (reproducible calculation input/output).
- Tax Register Entry (input/output tax and withholding records).
- Coretax File Format Registry (format, workflow, source, version, checksum and effective period).
- Coretax Export Run (frozen source set, validations, generated file metadata and hash).
- Coretax Import/Result Run (official return data, mapping and row-level outcomes).
- Tax Reconciliation Case (source-to-tax-register-to-GL differences).
- Tax Period Close (review, approvals, exceptions and evidence).

Do not create all these DocTypes before validating native ERPNext fit and the minimum viable data model.

## 4. Official format registry

For every workflow and file format, store:
- Tax workflow and document/report type.
- Official issuing authority and source URL.
- Retrieval date and responsible reviewer.
- Exact official template/schema filename and binary/text fixture.
- Format type (XML, XLSX, converter input/output, or other documented type).
- Version/effective date and supported tax period.
- SHA-256 checksum.
- XML namespaces, XSD/schema version and element constraints where applicable.
- Workbook sheet names/order, headers, exact column positions, data types, code lists, formulas, named ranges and protected ranges where applicable.
- Mandatory, conditional and mutually exclusive fields.
- Sanitized official or practitioner-reviewed sample input and expected output.
- Manual Coretax procedure, including whether converter, validation, signing or separate submission steps are required.
- Approval/review state and change history.

Template/schema revisions are explicit versioned changes. If a structure or checksum changes, block affected exports until mapping review and regression fixtures are updated. Do not silently accept approximate header matching or unknown XML elements.

## 5. Export and manual handoff workflow

### 5.1 Prepare
- Select company/branch, tax period, workflow and registered format version.
- Retrieve eligible source documents.
- Apply documented inclusion/exclusion rules for cancellations, returns, credit/debit adjustments and replacements.
- Freeze the selected source-document set and source versions for the export run.

### 5.2 Validate
- Company/branch tax identity and applicable NPWP/NIK/NITKU data.
- Customer/supplier identity and tax classification.
- Item goods/services classification, UOM and transaction code where required.
- Tax category, rate, effective date and rule version.
- DPP, discounts, allocation, tax base, charges, rounding and total consistency.
- Duplicate document/faktur references and invalid lifecycle combinations.
- Source document totals against tax registers and GL.
- Required fields, code lists and schema/template conformance.

Errors must be row/record/field-level, actionable and blocking when mandatory. Warnings may be overridden only by an authorized role with a reason and immutable audit event.

### 5.3 Generate and review
- Generate the exact registered XML or workbook/file format for the selected workflow.
- Preserve required schema, namespaces, element order, sheet names, headers, data types, code values, formulas and metadata as prescribed.
- Produce a validation report with source-document links and row/record/field references.
- Provide preview and download; never modify the original official template/schema fixture.
- Record export ID, actor, timestamp, selected period, format version/hash, source-document IDs/versions, generated-file hash and validation report.
- Ensure deterministic output for identical source data and format version where the specification permits.

### 5.4 Manual Coretax handoff
- User downloads the file and manually imports/uploads it using the documented Coretax workflow.
- User performs all required portal-side validation, signing/authorization and submission steps.
- User attests the action in Lumivara with actor and timestamp. This attestation is not proof of acceptance.
- Record receipt/reference and final status only from actual Coretax evidence.
- If an official result file is available, import it only after registering and testing its format.

### 5.5 Corrections and reconciliation
- Reconcile accepted/rejected/returned records against the export run, source documents, tax register and GL.
- Corrections create a new export run linked to the previous run; never overwrite historical evidence.
- Preserve row-level outcomes and reasons.
- Period close blocks unresolved material differences unless an authorized approver records a reason and disposition.

## 6. Tax calculation and accounting policy

- Rates, tax bases, exemptions, transaction codes and rules are effective-dated and company/context aware.
- No rate or threshold is hard-coded from an old README, sample data or unverified secondary source.
- PPN scenarios explicitly test DPP, discounts, charges/freight where relevant, rounding, returns, credit notes, replacement and cancellation.
- PPh categories, withholding bases, timing and counterparty treatment must be validated against current official rules and practitioner-reviewed examples.
- Distinguish accounting recognition date, invoice/document date, tax event date and tax period where applicable.
- Each calculation stores rule version, inputs, outputs and rounding method for reproducibility.
- Tax-to-GL reconciliation is mandatory before period close.
- A tax practitioner/qualified finance reviewer must approve the rule matrix and golden examples before production use. The software is an operational aid, not a legal/tax opinion.

## 7. Required fixtures and tests

For every registered workflow/format:
- Official source and effective date are verified.
- Original template/schema opens/parses successfully using the selected library/parser.
- Generated XML validates against the applicable official XSD/schema when available; generated workbook preserves exact required structure.
- Required fields, element/column order, data types, code lists and conditional logic pass.
- Negative tests for missing/invalid identities, invalid codes, duplicate references and unsupported lifecycle combinations pass.
- Repeated generation is deterministic where applicable.
- No source document is duplicated or omitted.
- Re-import/round-trip checks are idempotent where an official return/result file exists.
- Changed schema/template hash fails closed until reviewed.
- Large-period export meets an agreed performance budget.
- Exported totals reconcile to tax registers and GL.
- Permissions prevent unauthorized export, upload attestation, result recording and period close.

Golden scenarios should include:
- Domestic taxable sale and purchase.
- Non-taxable/out-of-scope transactions where applicable.
- Mixed goods/services, multiple lines and UOM mapping.
- Header/line discounts and allocation/rounding.
- Partial delivery/invoice and partial returns.
- Credit/debit notes, cancellation and replacement.
- PPh withholding as payer and recipient where relevant.
- Multiple branches/NITKU and incomplete identity data.
- Duplicate references and corrected source documents.
- Accounting date and tax date differing where legally/operationally applicable.

## 8. Security and audit requirements

- Do not commit live tax identifiers, customer/supplier data, production workbooks, certificates or credentials.
- Use synthetic or sanitized fixtures in CI.
- Restrict tax export, manual-upload attestation, result recording and period-close actions by role.
- Store generated artifacts in access-controlled document storage, not public Git.
- Log who selected, validated, generated, downloaded, attested upload, recorded result and reconciled each export.
- Keep immutable history of export versions and correction lineage.
- Define retention, encryption and backup policy for generated tax evidence.

## 9. Implementation sequence and gates

1. Complete Odoo accounting/localization fit-gap and define the single-ledger ERPNext↔Odoo posting boundary.
2. Inventory current official Coretax workflows and file formats individually.
3. Collect official current XML schemas/samples and/or Excel templates/converter specifications as applicable.
4. Complete practitioner-reviewed tax rule matrix and source-to-format mapping.
5. Build the minimal format registry and schema-drift detection.
6. Build Tax Engine records and server-side validators.
7. Implement one high-value workflow end-to-end before expanding to other forms.
8. Add format-specific generation, validation report, review/download and manual-upload attestation.
9. Add result recording/import and tax-to-GL reconciliation.
10. Expand PPN/PPh coverage only with golden fixtures and passing regression tests.

## 10. Explicit exclusions

- DJP/Coretax API integration.
- Automated login or browser upload to Coretax.
- Claims that an export was submitted or accepted without evidence.
- Automatic tax advice or unreviewed hard-coded rates.
- Running ERPNext and Odoo as parallel live accounting ledgers or duplicating AR/AP.
- Making EIL a required dependency of ERPNext core.
- Guessing official template/schema structures or tax rules.


## 10. Verified Odoo/Coretax evidence register (2026-12-17)

The following official documentation was checked during the P5 architecture review. Treat it as a capability lead with a defined scope, not as proof that the selected Odoo build is installed, licensed, configured or accepted by a tax practitioner.

### 10.1 Odoo Indonesian localization — e-Faktur Coretax XML

Official Odoo 20.0 documentation lists these Indonesian localization modules:

- `l10n_id` — default Indonesian fiscal localization package.
- `l10n_id_efaktur` — e-Faktur invoice export features.
- `l10n_id_efaktur_coretax` — generation of XML files for Coretax.

The documented e-Faktur path requires Indonesian customer country, partner PKP status, company NPWP, product e-Faktur product code, UoM e-Faktur code where applicable, and a transaction code. After invoice confirmation, the user downloads the e-Faktur XML. The downloaded XML is then uploaded in Coretax; the tax invoice number is generated by Coretax, not Odoo. Odoo documentation also states that once the XML is downloaded, it cannot be changed and subsequent downloads retrieve the original file.

Source: [Odoo 20.0 — Indonesia fiscal localization](https://www.odoo.com/documentation/20.0/id/applications/finance/fiscal_localizations/indonesia.html).

**Scope boundary:** this verifies a documented Odoo route for e-Faktur XML generation only. It does not establish Odoo support for every PPN attachment, input invoice, return/correction, PPh/e-Bupot, annual SPT, or every Coretax import workflow. It also does not establish Community/Enterprise availability, license obligations, selected-version compatibility, or correct output for Lumivara's real tax cases. Those require source/manifest and runtime verification plus golden fixtures and practitioner review.

**Important integration consequence:** because the generated XML is immutable after download, the tax-document queue must preserve the exact source invoice snapshot, Odoo document/version reference, generated file hash, generation timestamp, transaction code and export history. Corrections must follow the official cancellation/replacement/correction workflow; do not overwrite an already generated XML or silently regenerate it as if it were the same document.

### 10.2 DJP official Coretax XML evidence

DJP's official template/converter page states that Coretax import uses XML and lists workflow-specific templates/converters. The page was updated 20 November 2026 and explicitly documents:

- CSV-to-XML routes for examples including withholding evidence, invoices and selected corporate SPT attachments.
- PDF-to-XML routes for selected corporate SPT attachments.
- Additional NITKU and document-specific fields/validation, including NPWP, NITKU, tax-object code and tax rate.
- Separate downloads for e-Bupot, invoices, annual SPT, periodic PPN and other categories; the file format/template is workflow-specific.

Sources: [DJP — Template XML dan Konverter Excel ke XML](https://www.pajak.go.id/id/kenali-coretax/spt-tahunan/template-xml) (updated 20 Nov 2026); [DJP Coretaxpedia — template impor data](https://www.pajak.go.id/id/coretaxpedia/templat-impor-data-ke-coretax-djp); [DJP Coretaxpedia — upload XML bupot](https://www.pajak.go.id/id/coretaxpedia/upload-xml-bupot).

**Scope boundary:** this supports the existing architecture decision that XML is the Coretax import format where a supported import workflow exists, with official templates/converters varying by tax document. It does not mean every workflow accepts one generic XML schema, and it does not prove portal upload, signature, submission or acceptance. Manual authorized Coretax actions and evidence capture remain required unless an official supported integration is independently verified.

### 10.3 P5 verification tasks opened by this evidence

1. Inspect the selected Odoo version's actual addon source and manifest for `l10n_id`, `l10n_id_efaktur`, and `l10n_id_efaktur_coretax`; record license and edition availability from source, not secondary articles.
2. Install the exact candidate Odoo build in a disposable environment and test the documented e-Faktur path with sanitized representative cases.
3. Compare generated XML against the current DJP template/schema and a valid golden fixture; validate required company/partner/product/UoM/transaction-code data, decimals, rounding, corrections, returns and duplicates.
4. Determine separately which PPN input/return, PPh/e-Bupot and annual/periodic SPT workflows are supported natively, need official template/converter staging, or require manual key-in.
5. Preserve immutable export evidence and explicit correction/replacement lineage; never equate file generation with Coretax acceptance.
6. Obtain tax-practitioner review before enabling any statutory workflow.

Until these tasks pass, status remains **DOCUMENTED CAPABILITY / NOT YET VERIFIED IN LUMIVARA RUNTIME**.


### 10.4 Odoo source-code and license inspection — Odoo 19.0

The public `odoo/odoo` repository was inspected directly at branch `19.0`:

- [`l10n_id_efaktur_coretax/__manifest__.py`](https://github.com/odoo/odoo/blob/19.0/addons/l10n_id_efaktur_coretax/__manifest__.py) identifies the module as “Indonesia E-faktur (Coretax)”, declares `license: LGPL-3`, `installable: True`, `auto_install: True`, and depends on `l10n_id`. The base [`l10n_id` manifest](https://github.com/odoo/odoo/blob/19.0/addons/l10n_id/__manifest__.py) is also LGPL-3.
- The module includes its own tests ([Coretax validation tests](https://github.com/odoo/odoo/blob/19.0/addons/l10n_id_efaktur_coretax/tests/test_l10n_id_efaktur_coretax.py) and [download tests](https://github.com/odoo/odoo/blob/19.0/addons/l10n_id_efaktur_coretax/tests/test_l10n_id_efaktur_download.py)), a dedicated `l10n_id_efaktur_coretax.document` model, XML template generation and a user-authenticated attachment download route.
- The inspected model associates the generated Coretax XML with posted customer invoices (`out_invoice`) and transaction codes. It is not a general PPh/e-Bupot or full annual SPT export engine.
- The source contains an explicit `action_regenerate` path that can regenerate the XML attachment. This is more nuanced than the user documentation's statement that subsequent downloads return the original file. Lumivara must therefore treat regeneration as a privileged, audited correction action with preserved old-file hash/version and lineage, rather than assume the attachment is technically immutable.
- The Odoo 19.0 public `account` module manifest is LGPL-3 but describes the app as “Invoicing”. The Enterprise-only `account_accountant` addon was not present in the public `odoo/odoo` repository lookup. This review therefore does **not** certify that every advanced accounting, bank reconciliation, reporting or localization capability required by Lumivara is available in Community Edition.
- A direct lookup of `addons/l10n_id_efaktur_coretax/__manifest__.py` in the public `odoo/odoo` branch `20.0` returned 404, although the Odoo 20.0 documentation lists the module. Treat the Odoo 20 documentation/source-package discrepancy as an explicit version verification item; do not assume the 19.0 source package is identical in 20.0.

**Decision impact:** the e-Faktur Coretax XML capability has a verified LGPL-3 source implementation in Odoo 19.0 Community code. This is positive evidence for a no-license-cost export component, but it does not settle the user's full Odoo Community-vs-Enterprise accounting decision. The exact Odoo version/edition must be selected only after the required GL, AR/AP, bank reconciliation, statutory reports, multi-company needs and all required modules have been tested against a clean candidate installation and license-reviewed.


### 10.5 Odoo 19 Coretax module — behavior and coverage audit

A direct read of the Odoo 19.0 addon source and its test suite establishes additional scope limits:

- `account_move.py` validates posted Indonesian customer invoices, PKP/customer identity, NPWP, buyer document fields, transaction codes, PPN/STLG tax groups and code-specific zero-rate/positive-rate conditions before XML generation.
- `account_move_line.py` computes e-Faktur line values, including `TaxBase`, `OtherTaxBase`, discount, VAT and STLG. For some transaction/tax combinations it calculates `OtherTaxBase = DPP × 11/12` and applies a 12% VAT rate to that base. This is a source-code implementation detail, **not** an approved rule for every product, customer, tax period or transaction. Golden tests against current DJP instructions and practitioner review remain mandatory.
- The reviewed `download_efaktur` eligibility method explicitly rejects any move whose type is not `out_invoice`. The `l10n_id_efaktur_coretax.document` model's XML-generation guard likewise rejects non-customer-invoice records. Although its relation domain mentions `out_refund`, the generation path does not accept credit notes. The inspected module test names cover invoice validation, transaction codes, XML generation, multiple lines/invoices, luxury/STLG and discounts; no refund/credit-note test is present in that suite.
- Consequently, do not mark customer returns, credit notes, replacement/correction e-Faktur or incoming tax invoice processing as supported by this module. Map each to the applicable current official Coretax workflow and prove it separately.

Relevant source: [account_move.py](https://github.com/odoo/odoo/blob/19.0/addons/l10n_id_efaktur_coretax/models/account_move.py), [account_move_line.py](https://github.com/odoo/odoo/blob/19.0/addons/l10n_id_efaktur_coretax/models/account_move_line.py), [efaktur_document.py](https://github.com/odoo/odoo/blob/19.0/addons/l10n_id_efaktur_coretax/models/efaktur_document.py), [Coretax tests](https://github.com/odoo/odoo/blob/19.0/addons/l10n_id_efaktur_coretax/tests/test_l10n_id_efaktur_coretax.py).

**New explicit gap:** customer credit notes/returns, replacement/correction documents and input e-Faktur must remain P5 workflow gaps until a supported, current official route is mapped and tested. Do not work around this by modifying Odoo source or by exporting a customer invoice as a credit note.


### 10.6 Odoo Community vs Enterprise — accounting feature and OCA alternative audit

The official Odoo edition comparison and Odoo 19 documentation make an important distinction:

- Odoo Community is the open-source core; Odoo Enterprise is the licensed edition.
- The official edition comparison places **Comprehensive Accounting** — including General Ledger, bank statement reconciliation, analytic accounting, vendor-bill OCR, budgets, check writing, consolidation, localizations and reports — under Enterprise. The same comparison lists Invoicing separately.
- Odoo 19's [Accounting and Invoicing documentation](https://www.odoo.com/documentation/19.0/applications/finance/accounting.html) explicitly distinguishes the standalone Invoicing app (invoices, payments and vendor bills) from the comprehensive Accounting app with reports, bank reconciliation, budgets, asset management and more.
- Odoo's [bank synchronization documentation](https://www.odoo.com/documentation/19.0/applications/finance/accounting/bank/bank_synchronization.html) states that direct bank synchronization requires a valid Odoo Enterprise subscription. Manual statement import is a separate capability and can be evaluated with OCA modules.

Official source: [Odoo Editions Comparison](https://www.odoo.com/page/editions).

#### OCA Community candidate — source manifests inspected on branch 19.0

A no-Odoo-license-cost candidate may be assembled from Odoo Community plus selected OCA modules. The following public source manifests were inspected directly:

| Module | Version inspected | Manifest license | Role / boundary |
|---|---:|---|---|
| `account_reconcile_oca` | 19.0.1.2.3 | AGPL-3 | Community reconciliation workspace; depends on `account_statement_base` |
| `account_financial_report` | 19.0.0.0.27 | AGPL-3 | General ledger, trial balance, aged partner, journal and VAT reports; depends on `account`, `date_range`, `report_xlsx` |
| `account_statement_import_file` | 19.0.1.0.1 | LGPL-3 | Manual statement file import; manifest labels development status “Mature” |
| `account_statement_import_sheet_file_xlsx` | 19.0.2.0.0 | AGPL-3 | XLSX statement import |
| `account_asset_management` | 19.0.1.0.5 | AGPL-3 | Community asset-management alternative; depends on `account` and `report_xlsx_helper` |

Source manifests: [OCA/account-reconcile](https://github.com/OCA/account-reconcile/tree/19.0), [OCA/account-financial-reporting](https://github.com/OCA/account-financial-reporting/tree/19.0), [OCA/bank-statement-import](https://github.com/OCA/bank-statement-import/tree/19.0), [OCA/account-financial-tools](https://github.com/OCA/account-financial-tools/tree/19.0).

**Assessment:** this is a credible open-source candidate worth a disposable installation and fit-gap before paying for Enterprise. It is not yet a verified drop-in replacement for Odoo Enterprise Accounting. OCA modules have their own licenses (including AGPL-3); review each module's manifest and obligations, dependency chain, maintenance, security, install/migration behavior and upgrade compatibility. Confirm that the exact combination supplies all required ledgers, reports, bank import/reconciliation, assets, period locks, analytic dimensions, multi-company and Indonesia localization without conflicting overrides.

#### P5 implementation choice

1. If no-license-cost operation is a hard constraint, test **Odoo Community 19.0 + a curated OCA 19.0 accounting stack** first in a disposable environment. Record every addon/version/manifest license and run the Lumivara accounting golden test pack.
2. In parallel, retain Odoo Enterprise as the commercial reference baseline so the capability gap and actual subscription value are measurable.
3. Select only after comparing functional completeness, legal/license obligations, maintenance/security burden, Indonesian localization, upgrade risk and total operating cost.
4. Do not label Community + OCA “full accounting ready” until all required P4/P5 tests and practitioner review pass.

This finding materially changes the Odoo cost/edition fit-gap and is tracked in [P5 Issue #3](https://github.com/saintmi/lumivara-erp/issues/3).
