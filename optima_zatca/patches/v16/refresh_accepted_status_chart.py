import json

import frappe


def execute():
    """Synchronize the corrected application-owned chart on existing sites."""
    name = "Zatca Accepted Status"
    if not frappe.db.exists("Dashboard Chart", name):
        return

    chart = frappe.get_doc("Dashboard Chart", name)
    if not chart.is_standard or chart.module != "Optima Zatca":
        return

    filters = json.loads(chart.filters_json or "[]")
    if not any(
        isinstance(row, list)
        and len(row) >= 4
        and row[:3] == ["Optima Zatca Logs", "status", "in"]
        and isinstance(row[3], list)
        and any(value is None or value == "" for value in row[3])
        for row in filters
    ):
        return

    frappe.reload_doc(
        "optima_zatca", "dashboard_chart", "zatca_accepted_status", force=True
    )
    chart.reload()
    expected = ["Optima Zatca Logs", "status", "in", ["Success", "Warning"]]
    if not any(
        isinstance(row, list) and row[:4] == expected
        for row in json.loads(chart.filters_json or "[]")
    ):
        frappe.throw("ZATCA accepted status chart synchronization failed")
