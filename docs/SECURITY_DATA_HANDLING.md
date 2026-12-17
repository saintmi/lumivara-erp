# Lumivara — Security, Secrets and Data Handling Policy

Last updated: 2026-12-17  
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
