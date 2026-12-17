# Lumivara-owned integration proof on pinned upstream ERPNext.
# This file is copied into the disposable CI bench; it does not modify upstream source.
import frappe
from frappe.utils import add_days, getdate

from erpnext.tests.utils import ERPNextTestSuite
from erpnext.stock.doctype.item.test_item import make_item
from erpnext.buying.doctype.purchase_order.test_purchase_order import create_purchase_order
from erpnext.buying.doctype.purchase_order.purchase_order import make_purchase_receipt as make_receipt_from_po
from erpnext.stock.doctype.purchase_receipt.test_purchase_receipt import make_purchase_receipt
from erpnext.stock.doctype.purchase_receipt.purchase_receipt import make_purchase_invoice
from erpnext.stock.doctype.stock_entry.test_stock_entry import make_stock_entry
from erpnext.stock.doctype.delivery_note.test_delivery_note import create_delivery_note
from erpnext.stock.doctype.delivery_note.delivery_note import make_sales_invoice
from erpnext.selling.doctype.sales_order.test_sales_order import make_sales_order
from erpnext.selling.doctype.sales_order.sales_order import make_delivery_note as make_delivery_note_from_so
from erpnext.accounts.doctype.payment_entry.payment_entry import get_payment_entry
from erpnext.stock.doctype.serial_and_batch_bundle.test_serial_and_batch_bundle import (
    get_batch_from_bundle,
    get_serial_nos_from_bundle,
)
from erpnext.stock.doctype.serial_and_batch_bundle.serial_and_batch_bundle import get_auto_batch_nos


COMPANY = "_Test Company with perpetual inventory"
WAREHOUSE = "Stores - TCP1"
COST_CENTER = "Main - TCP1"
COGS = "Cost of Goods Sold - TCP1"


class TestLumivaraP1Transactions(ERPNextTestSuite):
    def setUp(self):
        super().setUp()
        # Only load doctypes with declared ERPNext test-record fixtures.
        # Purchase Order, Sales Order and Sales Invoice helpers create their own records.
        self.load_test_records("Purchase Receipt")
        self.load_test_records("Stock Entry")

    def assert_balanced_gl(self, voucher_type, voucher_no):
        rows = frappe.get_all(
            "GL Entry",
            filters={"voucher_type": voucher_type, "voucher_no": voucher_no, "is_cancelled": 0},
            fields=["debit", "credit"],
        )
        self.assertTrue(rows, f"No GL Entry rows for {voucher_type} {voucher_no}")
        debit = sum(row.debit for row in rows)
        credit = sum(row.credit for row in rows)
        self.assertAlmostEqual(debit, credit, places=2)
        self.assertGreater(debit + credit, 0)
        return rows

    def test_lumivara_procure_to_pay_stock_and_gl(self):
        purchase_order = create_purchase_order(
            company=COMPANY,
            supplier="_Test Supplier",
            item_code="_Test Item",
            warehouse=WAREHOUSE,
            qty=2,
            rate=125,
        )
        self.assertEqual(purchase_order.docstatus, 1)
        receipt = make_receipt_from_po(purchase_order.name)
        receipt.insert()
        receipt.submit()
        receipt.reload()
        self.assertEqual(receipt.docstatus, 1)
        self.assertEqual(receipt.items[0].purchase_order, purchase_order.name)
        self.assert_balanced_gl("Purchase Receipt", receipt.name)
        sle = frappe.get_all(
            "Stock Ledger Entry",
            filters={
                "voucher_type": "Purchase Receipt",
                "voucher_no": receipt.name,
                "item_code": "_Test Item",
                "warehouse": WAREHOUSE,
                "is_cancelled": 0,
            },
            fields=["actual_qty"],
        )
        self.assertAlmostEqual(sum(row.actual_qty for row in sle), 2)

        invoice = make_purchase_invoice(receipt.name)
        if not frappe.db.exists("Purchase Invoice", invoice.name):
            invoice.insert()
        if invoice.docstatus == 0:
            invoice.submit()
        self.assertEqual(invoice.docstatus, 1)
        self.assert_balanced_gl("Purchase Invoice", invoice.name)
        self.assertGreater(
            frappe.db.get_value("Purchase Invoice", invoice.name, "grand_total"), 0
        )

    def test_lumivara_order_to_cash_stock_gl_and_payment(self):
        make_stock_entry(
            item_code="_Test Item",
            target=WAREHOUSE,
            qty=3,
            basic_rate=80,
            company=COMPANY,
        )
        sales_order = make_sales_order(
            company=COMPANY,
            customer="_Test Customer",
            item_code="_Test Item",
            warehouse=WAREHOUSE,
            qty=1,
            rate=200,
            selling_price_list="_Test Price List",
        )
        self.assertEqual(sales_order.docstatus, 1)
        delivery = make_delivery_note_from_so(sales_order.name)
        delivery.insert()
        delivery.submit()
        delivery.reload()
        self.assertEqual(delivery.docstatus, 1)
        self.assertEqual(delivery.items[0].against_sales_order, sales_order.name)
        delivery_sle = frappe.get_all(
            "Stock Ledger Entry",
            filters={
                "voucher_type": "Delivery Note",
                "voucher_no": delivery.name,
                "item_code": "_Test Item",
                "warehouse": WAREHOUSE,
                "is_cancelled": 0,
            },
            fields=["actual_qty"],
        )
        self.assertAlmostEqual(sum(row.actual_qty for row in delivery_sle), -1)

        invoice = make_sales_invoice(delivery.name)
        if not frappe.db.exists("Sales Invoice", invoice.name):
            invoice.insert()
        if invoice.docstatus == 0:
            invoice.submit()
        self.assertEqual(invoice.docstatus, 1)
        self.assert_balanced_gl("Sales Invoice", invoice.name)

        payment = get_payment_entry(
            "Sales Invoice", invoice.name, bank_account="_Test Bank - TCP1"
        )
        payment.reference_no = "LUMIVARA-P1-CI"
        payment.reference_date = frappe.utils.today()
        payment.insert()
        payment.submit()
        self.assertEqual(payment.docstatus, 1)
        self.assert_balanced_gl("Payment Entry", payment.name)
        outstanding = frappe.db.get_value("Sales Invoice", invoice.name, "outstanding_amount")
        self.assertAlmostEqual(outstanding, 0, places=2)

    def test_lumivara_batch_traceability_and_expired_stock_block(self):
        item = make_item(
            properties={
                "is_stock_item": 1,
                "has_batch_no": 1,
                "create_new_batch": 1,
                "batch_number_series": "LUM-P1-BATCH-.#####",
            }
        )
        receipt = make_purchase_receipt(
            company=COMPANY,
            item_code=item.name,
            warehouse=WAREHOUSE,
            supplier_warehouse="Work In Progress - TCP1",
            qty=2,
            rate=100,
        )
        batch_no = get_batch_from_bundle(receipt.items[0].serial_and_batch_bundle)
        self.assertTrue(batch_no)
        valid_delivery = create_delivery_note(
            company=COMPANY,
            customer="_Test Customer",
            item_code=item.name,
            warehouse=WAREHOUSE,
            cost_center=COST_CENTER,
            expense_account=COGS,
            qty=1,
            rate=150,
            batch_no=batch_no,
            do_not_save=True,
        )
        valid_delivery.insert()
        valid_delivery.submit()
        delivered_batch = get_batch_from_bundle(
            valid_delivery.items[0].serial_and_batch_bundle
        )
        self.assertEqual(delivered_batch, batch_no)

        frappe.db.set_value("Batch", batch_no, "expiry_date", add_days(getdate(), -2))
        blocked_delivery = create_delivery_note(
            company=COMPANY,
            customer="_Test Customer",
            item_code=item.name,
            warehouse=WAREHOUSE,
            cost_center=COST_CENTER,
            expense_account=COGS,
            qty=1,
            rate=150,
            batch_no=batch_no,
            do_not_save=True,
        )
        from erpnext.exceptions import BatchExpiredError
        self.assertRaises(BatchExpiredError, blocked_delivery.insert)


    def test_lumivara_fefo_batch_ordering(self):
        item = make_item(
            properties={
                "is_stock_item": 1,
                "has_batch_no": 1,
                "create_new_batch": 1,
                "batch_number_series": "LUM-P1-FEFO-.#####",
            }
        )
        early_receipt = make_purchase_receipt(
            company=COMPANY,
            item_code=item.name,
            warehouse=WAREHOUSE,
            supplier_warehouse="Work In Progress - TCP1",
            qty=1,
            rate=100,
        )
        late_receipt = make_purchase_receipt(
            company=COMPANY,
            item_code=item.name,
            warehouse=WAREHOUSE,
            supplier_warehouse="Work In Progress - TCP1",
            qty=1,
            rate=100,
        )
        early_batch = get_batch_from_bundle(early_receipt.items[0].serial_and_batch_bundle)
        late_batch = get_batch_from_bundle(late_receipt.items[0].serial_and_batch_bundle)
        self.assertNotEqual(early_batch, late_batch)
        frappe.db.set_value("Batch", early_batch, "expiry_date", add_days(getdate(), 20))
        frappe.db.set_value("Batch", late_batch, "expiry_date", add_days(getdate(), 60))

        available = get_auto_batch_nos(
            frappe._dict(
                {
                    "item_code": item.name,
                    "warehouse": WAREHOUSE,
                    "qty": 2,
                    "based_on": "Expiry",
                    "posting_date": frappe.utils.today(),
                    "posting_time": frappe.utils.nowtime(),
                    "ignore_reserved_stock": True,
                }
            )
        )
        self.assertGreaterEqual(len(available), 2)
        self.assertEqual(available[0].batch_no, early_batch)
        self.assertEqual(available[1].batch_no, late_batch)

    def test_lumivara_serial_traceability_receipt_to_delivery(self):
        item = make_item(
            properties={
                "is_stock_item": 1,
                "has_serial_no": 1,
                "serial_no_series": "LUM-P1-SERIAL-.#####",
            }
        )
        receipt = make_purchase_receipt(
            company=COMPANY,
            item_code=item.name,
            warehouse=WAREHOUSE,
            supplier_warehouse="Work In Progress - TCP1",
            qty=1,
            rate=100,
        )
        serials = get_serial_nos_from_bundle(receipt.items[0].serial_and_batch_bundle)
        self.assertEqual(len(serials), 1)
        delivery = create_delivery_note(
            company=COMPANY,
            customer="_Test Customer",
            item_code=item.name,
            warehouse=WAREHOUSE,
            cost_center=COST_CENTER,
            expense_account=COGS,
            qty=1,
            rate=150,
            serial_no=serials,
            do_not_save=True,
        )
        delivery.insert()
        delivery.submit()
        delivered_serials = get_serial_nos_from_bundle(
            delivery.items[0].serial_and_batch_bundle
        )
        self.assertEqual(delivered_serials, serials)
        self.assertIsNone(frappe.db.get_value("Serial No", serials[0], "warehouse"))
