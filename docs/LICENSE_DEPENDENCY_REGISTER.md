# Lumivara — License and Dependency Register

Last updated: 2026-12-17  
Status: **Initial register — legal review and full transitive dependency inventory remain open**  
Authority: [ROADMAP.md](../ROADMAP.md) · [ARCHITECTURE.md](ARCHITECTURE.md)

## 1. Policy

Lumivara must be self-hostable and maintainable under Lumivara-controlled source repositories and infrastructure. The project may build on mature open-source upstream software, but it must not depend on a proprietary SaaS vendor for core ERP, accounting, tax calculation, reporting or data custody.

“Lumivara-owned” means Lumivara controls its custom source code, deployment, configuration, data, backups, release process and ability to maintain a fork. It does not mean Lumivara owns upstream copyrights or can remove upstream license obligations.

No dependency may be introduced without:
- Source repository and exact tag/commit.
- License identifier and license text.
- Purpose and whether runtime/build/test-only.
- Maintainer and release cadence.
- Security and vulnerability review.
- Upgrade/migration impact.
- Data export and exit path.
- Explicit approval for any paid/proprietary service dependency.

## 2. Current direct platform dependencies

| Component | Purpose | License evidence | Candidate / status | Runtime dependency? | Lumivara control |
|---|---|---|---|---|---|
| Frappe Framework | Application framework, ORM, permissions, Desk, jobs | MIT; verify exact pinned source LICENSE at pin ratification | v16.66.0 candidate; P1 run #24 passed | Yes | Pin exact commit, self-host, maintain extension app; fork only for proven blocker |
| ERPNext | ERP, stock, sales, buying and native Accounting/GL | GPL-3.0; verify exact pinned source LICENSE at pin ratification | v16.63.0 candidate; P1 run #24 passed | Yes | Pin exact commit, self-host, keep upstream close |
| MariaDB | Primary relational database | GPL-2.0 family; verify distribution/package obligations for deployed edition | CI service 11.8 candidate | Yes | Self-host, backup/restore, schema migration controls |
| Redis | Cache/queue/realtime backing service | BSD-3-Clause for Redis 7 source line; verify deployed artifact/license at pin | CI service Redis 7 candidate | Yes | Self-host, configure persistence/availability according to operational policy |
| Node.js | Build/runtime tooling for frontend assets | MIT | Node 24; CI verified 24.22.3 | Build-time | Pin CI/toolchain and reproduce builds |
| Python | Backend runtime | PSF License | Python 3.14; CI verified 3.14.10 | Runtime/build | Pin runtime and dependencies |
| Frappe Bench | Environment/CLI orchestration | MIT; verify exact installed package metadata | CI installed | Build/deploy tooling | Pin CLI and bench configuration |
| Frappe Docker | Container deployment scaffolding | MIT; verify exact pinned repository revision | Planned | Deployment | Pin images/compose; own deployment configuration |

Exact Frappe/ERPNext commits recorded by P1 run #24:
- Frappe: e3c5247fffaa20697c84d6acbda7e3d493c01d21
- ERPNext: 316a03a7b660b672b40f23c75c920128a924669e

P1 run #24 passed the install/smoke and nine upstream regression modules. Exact version pins remain candidates until the P1 exit gate and compatibility review pass.

## 3. Optional source/reference only — not installed as a required dependency

| Component | Purpose | License | Decision | Required safeguards |
|---|---|---|---|---|
| ERPNext Indonesia Localization (EIL) | Reference implementation for Indonesia tax fields, Coretax XML export and XLSX result import | AGPL-3.0 declared in app hooks and LICENSE | Optional audit/reference only; not installed in clean-core CI or required at runtime | Audit exact commit, license, dependencies, hooks, mandatory fields, DocTypes, permissions, import atomicity, XML mapping and tests before reuse |
| Odoo | Selected accounting and Indonesian tax platform | Community source is LGPL-3.0; Enterprise is proprietary; confirm exact edition/modules and obligations | Intended runtime for sole GL/AR/AP/tax; production selection gated by P4/P5 version, license, security and localization review | Verify edition, version, module licenses, localization, hosting, security, upgrade and support model before deployment |
| PJAP providers | Potential optional tax-service channel | Commercial/contract-specific | Not required for core product | No dependency for tax calculation, reporting or Coretax file generation |

EIL source audit commit: 4c5273d14370920f3517fa75780fa497a0787c02. Its Branch custom field branchs_nitku is marked required, and this changes baseline ERPNext Branch creation behavior. See [ERPNext_FIT_GAP.md §6.1](ERPNext_FIT_GAP.md).

## 4. External systems and non-vendor dependencies

| External system | Required interaction | Dependency policy |
|---|---|---|
| DJP Coretax | Workflow-specific XML/Excel/converter/manual file exchange | No API or automated browser login. User performs final portal steps. |
| Banks | Statement files (CSV/MT940 or bank-provided format) | File import and reconciliation; no bank API dependency for MVP |
| Email | SMTP or self-hosted mail relay | Optional transport; core ERP functions must work without email |
| Printers/scanners | Browser print and keyboard-wedge barcode scanners | Standard device interfaces; no proprietary device cloud |
| Official tax templates/schemas | DJP-published formats and reference values | Versioned fixtures, source URL, retrieval date and checksum; update process owned by Lumivara |

## 5. License and source ownership rules

- Preserve upstream LICENSE files, copyright notices and attribution.
- Do not copy AGPL-licensed EIL code into a proprietary Lumivara app without legal review and compliance with AGPL obligations.
- ERPNext GPL-3.0 obligations must be assessed for the complete distribution/hosting model.
- The Lumivara custom app's license and distribution model must be decided before external distribution or hosted commercial operation.
- Maintain a Software Bill of Materials (SBOM) for production releases, including Python, Node, system packages, container images and frontend assets.
- Pin direct and transitive dependencies with lockfiles or reproducible image digests.
- Run dependency vulnerability scans and update security patches through a reviewed compatibility pipeline.
- Keep secrets and production tax/customer data out of source control.
- Ensure every critical data domain has a documented export/backup/restore path.

## 6. Open work

| ID | Work | Status |
|---|---|---|
| LIC-01 | Verify exact license files for pinned Frappe/ERPNext commits | Open at P1 pin ratification |
| LIC-02 | Record exact MariaDB/Redis container image digests and licenses | Open |
| LIC-03 | Generate full transitive Python/Node/system SBOM | Open |
| LIC-04 | Decide Lumivara custom app license and distribution model | Open; legal review required |
| LIC-05 | Review GPL/AGPL obligations for hosted service and distribution | Open; qualified legal review |
| LIC-06 | Define dependency update and vulnerability response policy | Open |
| LIC-07 | Record source/ownership and exit strategy for every production dependency | In progress |

## 7. Non-goals

- Do not replace ERPNext merely to claim 100% original code.
- Odoo is an owner-selected accounting/tax runtime platform, subject to P4/P5 verification. Do not introduce any additional PJAP or other commercial service as a mandatory dependency without a separate decision.
- Do not fork upstream without a documented blocker and maintenance capacity.
- Do not remove or ignore open-source license obligations.
