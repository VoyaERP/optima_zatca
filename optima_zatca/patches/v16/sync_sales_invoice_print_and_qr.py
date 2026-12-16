from pathlib import Path

import frappe
from frappe.custom.doctype.custom_field.custom_field import create_custom_fields

from optima_zatca.setup.customizations import sales_invoice_payment_qr_fields


def execute():
    create_custom_fields({"Sales Invoice": sales_invoice_payment_qr_fields()}, update=True)
    sync_print_format()


def sync_print_format():
    name = "Zatca Sales Invoice"
    current = frappe.db.get_value(
        "Print Format", name, ["standard", "module", "doc_type"], as_dict=True
    )
    if not current or (current.standard, current.module, current.doc_type) != (
        "Yes", "Optima Zatca", "Sales Invoice"
    ):
        return

    base = Path(frappe.get_app_path(
        "optima_zatca", "optima_zatca", "print_format", "zatca_sales_invoice", "zatca_sales_invoice"
    ))
    frappe.db.set_value(
        "Print Format",
        name,
        {
            "html": base.with_suffix(".html").read_text(encoding="utf-8"),
            "css": base.with_suffix(".css").read_text(encoding="utf-8"),
        },
    )
    frappe.clear_document_cache("Print Format", name)
