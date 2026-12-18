# Lumivara — Security, Secrets and Data Handling Policy

Last updated: 2026-12-18  
Status: **Baseline policy — detailed security review and retention schedule remain P7 work**  
Authority: [ROADMAP.md](../ROADMAP.md) · [LICENSE_DEPENDENCY_REGISTER.md](LICENSE_DEPENDENCY_REGISTER.md)

## 1. Core principles

- Production data belongs to Lumivara and must remain under Lumivara-controlled storage, backup and access policy.
- Least privilege applies to users, service accounts, CI tokens, database accounts and deployment identities.
- Secrets are configuration, never source code.
- CI uses synthetic data and disposable infrastructure only.
- Tax files, tax identities, customer records, supplier records, bank data and production exports are confidential business information.
- Every sensitive action must be attributable and auditable.

## 2. Secret handling

Never commit:
- API tokens, GitHub tokens, passwords, private keys, certificates or signing credentials.
- Database credentials or production environment files.
- SMTP credentials, bank credentials or external service credentials.
- Coretax credentials or user session data.

Required controls:
- Store secrets in the deployment secret manager or protected environment configuration.
- Use least-privilege tokens scoped to required repository/actions.
- Separate development, staging and production credentials.
- Rotate exposed or expired credentials immediately; revoke old values.
- Do not print secrets in logs, exception messages, screenshots or generated reports.
- CI workflows must not require production credentials.
- Use environment templates containing variable names and safe placeholders only.

## 3. Data classification

| Classification | Examples | Handling |
|---|---|---|
| Public | Public product descriptions, published documentation | May be committed after review |
| Internal | Roadmaps, architecture, synthetic test results | Repository access according to project policy |
| Confidential | Customer/supplier details, pricing, bank data, tax identities, generated tax files | Restricted app/database access; encrypted backup and controlled export |
| Restricted | Credentials, private keys, signing certificates, production database dumps | Secret manager or encrypted vault only; never Git or ordinary attachments |

## 4. Test and development data

- Use synthetic records for CI and public test fixtures.
- Sanitize any user-provided workbook before it enters tests.
- Remove personal identifiers, tax numbers, bank references, addresses and real invoice numbers from shared fixtures unless explicitly authorized and safely redacted.
- Do not copy production databases to developer laptops without explicit approval and encryption.
- Keep fixture provenance, sanitization method and expected result documented.

## 5. Access and audit

- Enforce role-based access and company/branch/warehouse scoping.
- Tax export, manual-upload attestation, result recording and period-close actions require dedicated permissions.
- Sensitive exports require actor, timestamp, purpose and file hash.
- Changes to accounting policy, tax rules and template/schema registry require approval and version history.
- No user may silently rewrite submitted financial/tax history; corrections create linked new records.
- Review access logs and privileged-role membership periodically.

## 6. Backup, retention and recovery

- Database and private file storage must be backed up together.
- Backups must be encrypted and stored separately from the primary host.
- Define retention periods for invoices, tax files, receipts, audit evidence and backups based on applicable legal/business requirements.
- Perform restore rehearsals and record recovery time/data loss objectives before production.
- Production migration requires a verified backup, migration rehearsal and rollback plan.
- Destructive operations require explicit owner authorization.

## 7. Incident response

1. Contain suspected credential or data exposure; revoke/rotate affected credentials.
2. Preserve logs and relevant evidence.
3. Identify affected users, records, files and systems.
4. Restore from known-good backup if integrity is affected.
5. Record root cause, impact, remediation and preventive controls.
6. Notify affected parties or authorities where required by applicable law and approved incident procedure.

## 8. Open work

- Complete detailed threat model and security architecture review.
- Define exact retention schedule and legal basis for each record category.
- Define RPO/RTO, backup retention, restore frequency and offsite storage.
- Implement automated secret scanning, dependency scanning and vulnerability alerting.
- Complete role/permission penetration tests before P7.

## 9. UU PDP gap-mapping (UU No. 27/2022) — analysis for legal review

**Status: analysis only — this is not a compliance claim.** This section maps obligations under Indonesia's Personal Data Protection Law (UU No. 27 Tahun 2022 on Personal Data Protection) that appear relevant to Lumivara's processing onto the controls in this document and records explicit gaps. Article references are working citations for orientation only: they must be verified against the official law text and its implementing regulations by qualified Indonesian legal counsel before any compliance statement is made. The supervisory institution (Lembaga Pengelola) and several implementing regulations are still being operationalized, so obligations and details may change; re-verify before P7 and before any production go-live.

### 9.1 Processing context assumed by this mapping

- Lumivara (self-hosted ERP for an Indonesian medical-equipment and medical-consumables distributor) processes, at minimum: customer institution and contact person data (names, addresses, phone numbers, emails), bank account data used for collections, tax identities (NPWP and NIK where DJP workflows require them), supplier/principal contact data, employee/user account data and service records. Depending on legal review, some categories may qualify as personal data of a specific nature (e.g., health-related context via customer institutions, financial data) or remain general personal data.
- Roles: the distributor (the owner) is the data controller for customer, supplier and employee data; Lumivara the software is a tool operated on the controller's instructions. If Lumivara is ever operated as hosted SaaS for third parties, controller/processor allocation, contracts and instructions (Pasal 25–28 family) must be re-analyzed before that operation starts.

### 9.2 Obligation → current control → explicit gap

| # | UU PDP obligation (working reference) | Current control in this document | Explicit gap / required action | Owner / phase |
|---|---|---|---|---|
| 1 | Lawful basis and purpose recorded for each processing activity (Pasal 20–24) | §3 data classification and §5 access rules exist | No record-of-processing inventory (category, purpose, lawful basis). Build it with the owner; do not invent business policy | Owner + legal / P7 |
| 2 | Data subject rights: information, access, correction, deletion, objection, withdrawal of consent, portability (Pasal 5–11) | §5 audit trail; corrections create linked records (no silent rewrite of submitted history) | No data-subject request workflow (intake, identity check, SLA, response). Deletion requests must reconcile with statutory tax/accounting retention duties | Owner + legal / P7 |
| 3 | Retention limits and destruction once the purpose is reached (retention/destruction provisions) | §6 requires a retention schedule and encrypted backups | Retention schedule is explicitly open (§8). No automated destruction workflow. Statutory tax retention may override deletion requests — record the hierarchy | Owner + legal / P7 |
| 4 | Security of personal data appropriate to the risk (Pasal 35–36 family) | §2 secret handling, §5 access/audit, §6 encrypted off-host backups | No formally selected security control standard, no penetration tests yet (open in §8), no documented access-review cadence result | Tech + legal / P7 |
| 5 | Breach notification to data subjects and the authority within 3×24 hours of becoming aware (Pasal 46) | §7 incident response exists but is generic | Define the 3×24-hour notification path: decision authority, templates, authority contact channel, evidence pack; rehearse it once | Owner / P7 |
| 6 | Controller–processor contracts, processor acting only on documented instructions (Pasal 25–28 family) | Not covered in this baseline | Identify every processor that touches personal data (hosting provider, backup vendor, email relay, Odoo instance operator) and put DPAs/instruction scope in place | Owner + legal / P4–P7 |
| 7 | Cross-border transfer only with equivalent protection ensured (Pasal 47–49 family) | Not covered | Confirm data residency of every host, backup location and service; if any transfer abroad occurs, record the protection-equivalence basis | Owner / P7 |
| 8 | Specific-category data (health, financial) and prohibited categories (Pasal 16–17 and specific-data provisions) | §3 marks bank data and tax identities as confidential | Verify with legal whether any processed category is specific-category data and whether stricter basis rules apply; prohibited-category processing must be confirmed absent | Legal / P7 |
| 9 | Children's personal data requires parental consent (children's-data provisions) | Not applicable on the current B2B institutional scope | Confirm in the processing register that no minor's personal data is processed | Legal / P7 |
| 10 | Administrative and criminal sanction exposure, including the administrative fine mechanism (sanctions provisions; supervisory institution) | Not covered | Part of the legal-review risk assessment; monitor the operationalization of the supervisory institution and implementing regulations | Legal / P7 |

### 9.3 Explicit non-claims and residual risk

- This mapping does not assert compliance with UU No. 27/2022, nor that the article citations above are complete or current.
- No data protection impact assessment exists yet. If legal review confirms high-risk processing (for example health-related context or large-scale financial data), a DPIA is required before that processing is relied on.
- The supervisory institution and implementing regulations are still evolving; obligations may tighten or clarify. This section is a living gap register, not a one-time analysis.
- Residual risk is recorded here, not discharged: until qualified legal review closes these gaps, treat UU PDP obligations as open P7 gates alongside the threat model and the retention schedule.
