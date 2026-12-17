# P1 — Platform Compatibility and ERPNext Proof

Last updated: 2026-12-17  
Status: **TECHNICAL ACCEPTANCE PASS — upstream regression (1,132/1,132), clean-core smoke/install, and Lumivara-owned integration (5/5) verified; version pins ratified as the P1 CI baseline**  
Authority: [ROADMAP.md](../ROADMAP.md), Phase P1

## 1. Purpose and exit criteria

P1 proves that a reproducible, explicitly pinned Frappe/ERPNext core stack can be installed and expose the baseline DocTypes needed by Lumivara. Indonesian tax/localization apps are optional later-phase adapters and do not alter or block the core platform baseline.

P1 technical exit requires:
1. Clean disposable installation from exact source tags and commits.
2. Exact Frappe and ERPNext commits recorded in CI artifacts.
3. ERPNext installs and migrates without optional localization apps.
4. Baseline ERPNext master/transaction DocTypes exist.
5. Representative procure-to-pay and order-to-cash transactions submit successfully with stock and GL assertions.
6. Batch and serial lineage is demonstrated, including native expired-batch rejection and FEFO ordering.
7. Upstream regression suite and Lumivara-owned tests pass; compatibility risks are documented.

## 2. Ratified technical baseline

| Component | Version / ref | Observed evidence |
|---|---|---|
| Frappe Framework | v16.66.0 / `e3c5247fffaa20697c84d6acbda7e3d493c01d21` | exact tag and SHA in #25 and #38 artifacts |
| ERPNext | v16.63.0 / `316a03a7b660b672b40f23c75c920128a924669e` | exact tag and SHA in #25 and #38 artifacts |
| Python | 3.14.10 | CI artifacts |
| Node.js | 24.x (24.22.3) | CI artifacts |
| Database | MariaDB 11.8 service image | workflow configuration |
| Redis | Redis 7 service image | workflow configuration |
| Optional localization apps | none | installed-app artifacts contain exactly frappe and erpnext |

These pins are ratified as the **P1 CI compatibility baseline**, not as a production deployment approval or a guarantee that future upgrades are compatible. Upgrade candidates require a separate compatibility run and review.

## 3. Verified upstream regression evidence

[P1 run #25](https://github.com/saintmi/lumivara-erp/actions/runs/49946091341) completed successfully on commit `4c443c94160dcdb90cb3f1a380ee09f36efb5cdf`. Its inspected artifact ID is `17069011315`, SHA-256 `822e5a558432319e0d5bc28bebfc9778ad23e1cfed13acfc7c5b2b3479c49551`.

Nine selected ERPNext modules passed, totalling **1,132 tests**:
- Purchase Order: 114
- Purchase Receipt: 246
- Batch: 38
- Serial No: 13
- Sales Order: 153
- Delivery Note: 165
- Purchase Invoice: 140
- Sales Invoice: 177
- Payment Entry: 86

The artifact confirms exact source SHAs, installed apps `[frappe, erpnext]`, and smoke assertions PASS.

## 4. Verified Lumivara-owned integration evidence

[P1 run #38](https://github.com/saintmi/lumivara-erp/actions/runs/49952234148) completed successfully on commit `bbd44c4a179b3b3edb4001631b4091bd4a6cd329`. Its inspected artifact ID is `17069394286`, SHA-256 `d815c6e41b5796c06cd5463aed3aca30597479c6d5ccadfd309b898bc77c2e62`.

All five Lumivara-owned tests passed:
1. Procure-to-pay PO → Purchase Receipt → Purchase Invoice, stock and balanced GL.
2. Order-to-cash Sales Order → Delivery Note → Sales Invoice → Payment Entry, stock, balanced GL and outstanding balance.
3. Batch lineage and rejection of expired stock.
4. FEFO batch ordering by expiry.
5. Serial lineage from receipt through delivery.

Run #38 also passed clean install, smoke assertions and evidence upload. It intentionally skipped the upstream regression step because that step is an opt-in manual dispatch; the independently inspected #25 evidence remains valid because exact Frappe and ERPNext SHAs, installed apps and major runtime baseline match #38.

## 5. CI policy and regression reuse

The standard push gate runs disposable install, smoke checks and the five Lumivara-owned transaction tests. The complete nine-module upstream regression suite remains available through `workflow_dispatch` with `run_upstream_regressions=true`.

Reuse of #25 upstream evidence is permitted only while all of these remain unchanged:
- exact Frappe and ERPNext commit SHAs;
- relevant Python/Node and dependency/runtime baseline;
- workflow/test harness behavior affecting upstream execution;
- no changes to the selected upstream modules or compatibility-sensitive dependencies.

Re-run the upstream suite after any such change, when pins change, or before a deliberate platform upgrade. Never mark an upstream suite as run in a push job when it was skipped.

## 6. Scope boundaries and risks

- EIL is not installed or required for core P1. Its compatibility, licensing and tax behavior remain a separate optional adapter evaluation.
- P1 proves native expired-batch rejection and expiry ordering only. Lumivara quarantine, quality hold, recall, role-controlled release and override audit are custom P3 acceptance tests.
- CI uses disposable data and does not authorize production migration, production deployment, or destructive action.
- Tax calculations, official Coretax formats and legal interpretation are not covered by P1.

## 7. Exit decision

**P1 technical exit: PASS.** The clean install/smoke evidence, 1,132 upstream regression tests and five Lumivara-owned transaction/traceability tests have all been reviewed. Candidate pins are ratified as the P1 CI baseline only. Production authorization remains explicitly out of scope.

Evidence:
- [Upstream regression #25](https://github.com/saintmi/lumivara-erp/actions/runs/49946091341)
- [Lumivara integration #38](https://github.com/saintmi/lumivara-erp/actions/runs/49952234148)
- Workflow: [p1-erpnext-v16.yml](../.github/workflows/p1-erpnext-v16.yml)
- Test source: [test_lumivara_p1_transactions.py](../scripts/p1/test_lumivara_p1_transactions.py)
