#!/usr/bin/env bash
set -euo pipefail

BENCH_DIR="${1:?Usage: smoke.sh <bench-dir> <site-name>}"
SITE_NAME="${2:?Usage: smoke.sh <bench-dir> <site-name>}"
ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
OUT="$ROOT_DIR/p1-evidence"
mkdir -p "$OUT"

cd "$BENCH_DIR"

{
  echo "=== Runtime versions ==="
  python --version
  node --version
  yarn --version
  bench --version
  mariadb --version
  redis-cli -h 127.0.0.1 ping
  echo
  echo "=== Installed app versions ==="
  bench version
  echo
  echo "=== Installed apps on disposable site ==="
  bench --site "$SITE_NAME" list-apps
} | tee "$OUT/runtime-and-apps.txt"

./env/bin/python - <<'PY' | tee "$OUT/python-imports.txt"
import frappe
import erpnext
print("frappe:", frappe.__version__)
print("erpnext:", erpnext.__version__)
PY

bench --site "$SITE_NAME" execute frappe.get_installed_apps | tee "$OUT/site-installed-apps.txt"
grep -q "erpnext" "$OUT/site-installed-apps.txt"

required_doctypes=(
  "Customer" "Supplier" "Item" "Purchase Order" "Purchase Receipt"
  "Purchase Invoice" "Sales Order" "Delivery Note" "Sales Invoice"
  "Payment Entry" "Serial No" "Batch"
)
result="$(bench --site "$SITE_NAME" execute frappe.get_all --kwargs '{"doctype":"DocType","filters":{"name":["in",["Customer","Supplier","Item","Purchase Order","Purchase Receipt","Purchase Invoice","Sales Order","Delivery Note","Sales Invoice","Payment Entry","Serial No","Batch"]]},"fields":["name"]}')"
printf '%s\n' "$result" | tee "$OUT/doctypes-and-site-checks.txt"
for doctype in "${required_doctypes[@]}"; do
  if ! grep -Fq "$doctype" <<<"$result"; then
    echo "Required DocType missing: $doctype" | tee -a "$OUT/RESULT.txt"
    exit 1
  fi
done

echo "P1 smoke assertions: PASS" | tee "$OUT/RESULT.txt"
