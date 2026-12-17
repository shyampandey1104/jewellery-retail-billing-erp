from sqlalchemy.orm import Session
from app import models

def seed_initial_data(db: Session):
    if db.query(models.Ornament).count() == 0:
        for row in [{'huid_tag': 'HUID-9K4L2M', 'item_name': 'Bridal Temple Necklace Set', 'purity': '22K 916', 'net_weight_gm': 68.45, 'status': 'Active'}, {'huid_tag': 'HUID-7P2Q9R', 'item_name': 'Solitaire Diamond Ring', 'purity': '18K 750', 'net_weight_gm': 6.8, 'status': 'Active'}, {'huid_tag': 'HUID-3X8V1N', 'item_name': 'Antique Kundan Bangles (Pair)', 'purity': '22K 916', 'net_weight_gm': 42.1, 'status': 'Completed'}]:
            db.add(models.Ornament(**row))
    if db.query(models.KarigarOrder).count() == 0:
        for row in [{'voucher_no': 'KRG-201', 'karigar_name': 'Zaveri Craft Studio', 'fine_gold_issued_gm': 250.0, 'due_date': '2026-12-24', 'status': 'In Progress'}, {'voucher_no': 'KRG-202', 'karigar_name': 'Rajkot Bangle Works', 'fine_gold_issued_gm': 180.5, 'due_date': '2026-12-19', 'status': 'Completed'}]:
            db.add(models.KarigarOrder(**row))
    if db.query(models.JewelleryInvoice).count() == 0:
        for row in [{'invoice_no': 'SW-INV-701', 'customer_name': 'Mrs. Kavita Shah', 'net_gold_gm': 42.1, 'grand_total': 368400, 'status': 'Paid'}, {'invoice_no': 'SW-INV-702', 'customer_name': 'Mr. Deepak Patel', 'net_gold_gm': 18.5, 'grand_total': 162900, 'status': 'Paid'}]:
            db.add(models.JewelleryInvoice(**row))
    if db.query(models.SchemeAccount).count() == 0:
        for row in [{'scheme_no': 'GSP-1101', 'customer_name': 'Neha Deshpande', 'monthly_emi': 10000, 'paid_months': 9, 'status': 'Active'}, {'scheme_no': 'GSP-1102', 'customer_name': 'Alok Verma', 'monthly_emi': 25000, 'paid_months': 11, 'status': 'Completed'}]:
            db.add(models.SchemeAccount(**row))
    db.commit()
