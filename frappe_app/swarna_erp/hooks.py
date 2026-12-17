app_name = "swarna_erp"
app_title = "SwarnaERP Jewellery Showroom, Karigar & GST Billing ERP"
app_publisher = "Shyamkumar Pandey"
app_description = "Full-Stack Jewellery ERP — Live Gold Rates, HUID Hallmarked Stock, Karigar Metal Ledger & 3% GST POS"
app_email = "shyam@samwadini.in"
app_license = "MIT"

required_apps = ["frappe"]

scheduler_events = {
    "daily": [
        "swarna_erp.api.sync_daily_summary"
    ]
}
