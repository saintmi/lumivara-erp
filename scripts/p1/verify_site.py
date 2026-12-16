"""P1 disposable-site verification executed through `bench execute`."""

def main():
    import frappe

    required_apps = {"frappe", "erpnext", "erpnext_indonesia_localization"}
    installed_apps = set(frappe.get_installed_apps())
    missing_apps = sorted(required_apps - installed_apps)
    if missing_apps:
        raise RuntimeError(f"Missing installed apps: {missing_apps}")
    print("Installed apps:", ", ".join(sorted(installed_apps)))

    required_doctypes = [
        # ERPNext distribution, stock and accounting baseline
        "Customer", "Supplier", "Item", "Purchase Order", "Purchase Receipt",
        "Purchase Invoice", "Sales Order", "Delivery Note", "Sales Invoice",
        "Payment Entry", "Serial No", "Batch",
        # Indonesia localization and Coretax reference/export/import
        "Coretax XML Exporter", "CoreTax Importer",
        "CoreTax Transaction Code Ref", "CoreTax Barang Jasa Ref",
        "CoreTax Unit Ref",
    ]
    missing_doctypes = []
    for doctype in required_doctypes:
        found = frappe.db.exists("DocType", doctype)
        print(f"{doctype}: {'OK' if found else 'MISSING'}")
        if not found:
            missing_doctypes.append(doctype)

    if missing_doctypes:
        raise RuntimeError(f"Required DocTypes missing: {missing_doctypes}")

    print(f"PASS: {len(required_doctypes)} required ERPNext/EIL DocTypes are installed.")
