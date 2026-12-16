# Lumivara — Indonesia Tax and Coretax File Workflow

Last updated: 2026-12-17  
Status: **Specification baseline — implementation gated by P5 and official template fixtures**  
Authority: [ROADMAP.md](../ROADMAP.md)

## 1. Operating decision

Lumivara does not integrate with a presumed DJP/Coretax API. Coretax exchange is file-based:

1. Lumivara gathers transaction and tax data from ERPNext.
2. Lumivara validates tax identities, classifications, calculations and required fields.
3. Lumivara generates the applicable official Excel workbook template.
4. An authorized user reviews and downloads the workbook.
5. The user uploads the workbook manually in Coretax.
6. The user records the Coretax receipt/reference/status in Lumivara, or imports an official result file if the authority provides one.

Generating a workbook is not proof of upload, submission, acceptance or approval. UI status must distinguish Draft, Validated, Exported, Manually Uploaded (user-attested), and Result Recorded. Never infer a later status from an earlier one.

## 2. Architecture boundary

- ERPNext is the system of record for customers, suppliers, items, invoices, payments, stock and GL.
- A Lumivara-owned tax adapter owns Indonesian tax classification, effective-dated rules, workbook mapping, pre-export validation, reconciliation and audit evidence.
- The adapter must not require EIL to be installed.
- Optional third-party localization code may be evaluated as a reference, but must not be imported or installed into the core P1 test environment.
- Tax calculations and document validations must execute server-side. Client-side checks are convenience only.
- No browser automation, stored DJP credentials, API client, or hidden submission mechanism is in scope.

## 3. Template registry

Each official workbook template must be registered with:

- Tax workflow and form/type.
- Issuing authority/source URL and retrieval date.
- Official template filename and original binary retained as a fixture.
- Template version/effective date, file SHA-256 and supported tax period.
- Worksheet names and order.
- Required headers, exact column positions, data types, code lists and mandatory/conditional fields.
- Formula cells, protected ranges, named ranges and workbook-level metadata.
- Known sample workbook and expected generated output.
- Reviewer and approval status for mapping changes.

Template revisions are explicit versioned changes. Do not silently accept a changed workbook by approximate header matching. If a template's structure or hash changes, block export until its mapping is reviewed and tests are updated.

## 4. Export workflow

### 4.1 Prepare
- Select company/branch and tax period.
- Retrieve eligible ERPNext source documents.
- Apply documented inclusion/exclusion rules for cancellations, returns, credit/debit adjustments and replacements.
- Freeze the selected source-document set for the export run.

### 4.2 Validate
- Company/branch tax identity and relevant NPWP/NIK/NITKU data.
- Customer/supplier identity and tax classification.
- Item goods/services classification, UOM and transaction code where required.
- Tax category, rate and effective date.
- DPP, discount allocation, tax base, rounding and total consistency.
- Duplicate document/faktur references and invalid lifecycle combinations.
- Reconciliation of source document totals against tax registers and GL.

Errors are row-level and field-level, actionable, and block export when mandatory. Warnings may be overridden only by an authorized role with a reason and audit event.

### 4.3 Generate and review
- Generate the exact workbook structure for the registered template version.
- Preserve required sheet names, headers, order, data types, code values, formulas and metadata.
- Produce a validation report with source document links and row/field references.
- Provide preview and download; never modify the original template fixture.
- Record export ID, actor, timestamp, selected period, template version/hash, source-document IDs, generated-file hash and validation report.

### 4.4 Manual handoff and reconciliation
- User confirms manual upload in Coretax; record the attestation, timestamp and user.
- Record the resulting receipt/reference and status from actual Coretax evidence.
- Support importing an official result workbook/file only after its structure is registered and tested.
- Reconcile accepted/rejected/returned records against the export run and ERPNext source documents.
- Corrections create a new export run linked to the prior run; never overwrite historical evidence.

## 5. Tax calculation policy

- Tax rates and rules are effective-dated and company/context aware.
- No rate or tax threshold is hard-coded based solely on an old project README or sample data.
- PPN scenarios must explicitly test DPP, discounts, freight/charges where applicable, rounding, returns, credit notes, replacement and cancellation.
- PPh categories and withholding bases must be validated against current official rules and practitioner-reviewed examples.
- Each calculation stores rule version, inputs, outputs and rounding method for reproducibility.
- Tax-to-GL reconciliation is mandatory before period close.
- A tax practitioner must review the rule matrix and golden examples before production use. The software is an operational aid, not a legal/tax opinion.

## 6. Required test fixtures

P5 must not begin workbook implementation against guessed column names. First obtain official current templates and representative sanitized examples.

For every registered template:
- Original template opens successfully in the chosen XLSX library.
- Generated workbook retains required workbook structure and opens in Excel/LibreOffice.
- Exact worksheet/header/order/type assertions pass.
- Mandatory and conditional-field negative tests pass.
- Code-list and effective-date validation tests pass.
- Repeated generation is deterministic for identical source data and template version.
- No source document is duplicated or omitted.
- Re-import/round-trip checks are idempotent where an official return/result file exists.
- Changed template version/hash fails closed until reviewed.
- Large-period export completes within an agreed performance budget.
- Exported totals reconcile to tax register and GL fixtures.

Golden business scenarios should include:
- Domestic taxable sale and purchase.
- Non-taxable/out-of-scope transaction where applicable.
- Multiple invoice lines, mixed goods/services and UOM mapping.
- Header and line discounts, including discount allocation and rounding.
- Partial delivery/invoice and partial returns.
- Credit/debit notes, cancellation and replacement.
- PPh withholding as payer and as recipient where relevant.
- Multiple branches/NITKU and incomplete identity data.
- Duplicate invoice/faktur references and corrected source documents.

## 7. Security and audit requirements

- Do not commit live tax identifiers, customer/supplier data, production workbooks, certificates or credentials.
- Use synthetic or sanitized fixtures in CI.
- Restrict tax export, manual-upload attestation and period-close actions by role.
- Store generated artifacts in access-controlled document storage, not public Git.
- Log who selected, validated, generated, downloaded, attested upload, recorded result and reconciled each export.
- Keep immutable history of export versions and correction lineage.
- Define retention and backup policy for generated tax evidence.

## 8. Implementation sequence

1. Collect official current Excel templates and sanitized sample input/output workbooks.
2. Complete practitioner-reviewed tax rule matrix and source-to-template mapping.
3. Build template registry and schema-drift detection.
4. Build tax adapter data model and server-side validators.
5. Implement one high-value workflow end-to-end before expanding to other forms.
6. Add workbook generation, row-level report, download and manual-upload attestation.
7. Add result recording/import and tax-to-GL reconciliation.
8. Expand PPN/PPh coverage only with golden fixtures and passing regression tests.

## 9. Explicit exclusions

- DJP/Coretax API integration.
- Automated login or browser upload to Coretax.
- Claims that an export was submitted or accepted without evidence.
- Automatic tax advice or unreviewed hard-coded rates.
- Replacing ERPNext accounting/GL with a second accounting engine.
- Making EIL a required dependency of ERPNext core.
