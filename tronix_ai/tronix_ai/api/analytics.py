import frappe


def refresh_cache():
    try:
        from tronix_ai.tronix_ai.api.main import _get_live_data
        snapshot = _get_live_data()
        frappe.cache().set_value("tronix_ai_snapshot", snapshot, expires_in_sec=86400)
    except Exception as e:
        frappe.log_error(str(e), "Tronix AI Cache")
