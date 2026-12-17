"""Whitelisted Frappe API endpoints for SwarnaERP Jewellery Showroom, Karigar & GST Billing ERP."""
try:
    import frappe
except ImportError:
    frappe = None


def _whitelist(fn):
    return frappe.whitelist()(fn) if frappe else fn


@_whitelist
def get_erp_dashboard():
    """Return high-level KPI metrics for React frontend integration."""
    if not frappe:
        return {"status": "standalone", "app": "swarna_erp"}
    return {
        "app": "swarna_erp",
        "doctypes": ['Ornament', 'Karigar Order', 'Jewellery Invoice', 'Scheme Account'],
    }


def sync_daily_summary():
    """Scheduled daily job for automated notifications and ledger sync."""
    if frappe:
        frappe.logger().info("Running daily summary sync for swarna_erp")
