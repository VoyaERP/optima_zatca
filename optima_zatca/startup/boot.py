import frappe


def add_optima_payment_setting(boot_info):
    boot_info["zatca_phase"] = frappe.db.get_single_value("Zatca Main Settings" , "phase") or "Phase One"


def has_app_permission():
    """Keep app visibility aligned with the existing ZATCA Workspace roles."""
    return bool(set(frappe.get_roles()) & {"System Manager", "Zatca Manager"})
