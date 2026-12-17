    export const APP_META = {
  "title": "SwarnaERP Jewellery Showroom, Karigar & GST Billing ERP",
  "subtitle": "Full-Stack Jewellery ERP \u2014 Live Gold Rates, HUID Hallmarked Stock, Karigar Metal Ledger & 3% GST POS",
  "brand": "SwarnaERP",
  "accent": "yellow",
  "accentHex": "#ca8a04",
  "stack": "React 18 \u2022 FastAPI \u2022 Frappe Module"
};

    export const KPI_CARDS = [
  {
    "label": "22K Gold Rate (10g)",
    "value": "\u20b974,850",
    "delta": "+\u20b9420"
  },
  {
    "label": "Hallmarked Stock Weight",
    "value": "18.42 kg",
    "delta": "HUID 100%"
  },
  {
    "label": "Monthly Showroom Sales",
    "value": "\u20b93.42Cr",
    "delta": "+22.1%"
  },
  {
    "label": "Active Gold Saving Plans",
    "value": "615",
    "delta": "+48"
  }
];

    export const REVENUE_SERIES = [
  {
    "month": "Jul",
    "value": 180
  },
  {
    "month": "Aug",
    "value": 210
  },
  {
    "month": "Sep",
    "value": 245
  },
  {
    "month": "Oct",
    "value": 310
  },
  {
    "month": "Nov",
    "value": 365
  },
  {
    "month": "Dec",
    "value": 342
  }
];

    export const MODULES = [
  {
    "key": "ornaments",
    "label": "HUID Ornament Stock",
    "singular": "Ornament",
    "endpoint": "/api/ornaments",
    "fields": [
      {
        "name": "huid_tag",
        "label": "HUID / Tag #",
        "type": "text",
        "primary": true
      },
      {
        "name": "item_name",
        "label": "Ornament Name",
        "type": "text",
        "primary": true
      },
      {
        "name": "purity",
        "label": "Purity",
        "type": "select",
        "options": [
          "22K 916",
          "18K 750",
          "24K 999",
          "Platinum 950"
        ],
        "default": "22K 916"
      },
      {
        "name": "net_weight_gm",
        "label": "Net Wt (g)",
        "type": "number"
      },
      {
        "name": "status",
        "label": "Status",
        "type": "select",
        "options": [
          "Active",
          "Completed",
          "Pending"
        ],
        "default": "Active"
      }
    ],
    "seed": [
      {
        "id": 1,
        "huid_tag": "HUID-9K4L2M",
        "item_name": "Bridal Temple Necklace Set",
        "purity": "22K 916",
        "net_weight_gm": 68.45,
        "status": "Active"
      },
      {
        "id": 2,
        "huid_tag": "HUID-7P2Q9R",
        "item_name": "Solitaire Diamond Ring",
        "purity": "18K 750",
        "net_weight_gm": 6.8,
        "status": "Active"
      },
      {
        "id": 3,
        "huid_tag": "HUID-3X8V1N",
        "item_name": "Antique Kundan Bangles (Pair)",
        "purity": "22K 916",
        "net_weight_gm": 42.1,
        "status": "Completed"
      }
    ]
  },
  {
    "key": "karigar_ledger",
    "label": "Karigar Job Work",
    "singular": "Karigar Order",
    "endpoint": "/api/karigar_ledger",
    "fields": [
      {
        "name": "voucher_no",
        "label": "Issue #",
        "type": "text",
        "primary": true
      },
      {
        "name": "karigar_name",
        "label": "Karigar / Artisan",
        "type": "text",
        "primary": true
      },
      {
        "name": "fine_gold_issued_gm",
        "label": "Fine Gold Issued (g)",
        "type": "number"
      },
      {
        "name": "due_date",
        "label": "Delivery Date",
        "type": "date"
      },
      {
        "name": "status",
        "label": "Status",
        "type": "select",
        "options": [
          "In Progress",
          "Completed",
          "Pending"
        ],
        "default": "In Progress"
      }
    ],
    "seed": [
      {
        "id": 1,
        "voucher_no": "KRG-201",
        "karigar_name": "Zaveri Craft Studio",
        "fine_gold_issued_gm": 250.0,
        "due_date": "2026-12-24",
        "status": "In Progress"
      },
      {
        "id": 2,
        "voucher_no": "KRG-202",
        "karigar_name": "Rajkot Bangle Works",
        "fine_gold_issued_gm": 180.5,
        "due_date": "2026-12-19",
        "status": "Completed"
      }
    ]
  },
  {
    "key": "invoices",
    "label": "Showroom GST Billing",
    "singular": "Jewellery Invoice",
    "endpoint": "/api/invoices",
    "fields": [
      {
        "name": "invoice_no",
        "label": "Invoice #",
        "type": "text",
        "primary": true
      },
      {
        "name": "customer_name",
        "label": "Customer",
        "type": "text",
        "primary": true
      },
      {
        "name": "net_gold_gm",
        "label": "Gold Wt (g)",
        "type": "number"
      },
      {
        "name": "grand_total",
        "label": "Total incl. 3% GST",
        "type": "number"
      },
      {
        "name": "status",
        "label": "Status",
        "type": "select",
        "options": [
          "Paid",
          "Pending"
        ],
        "default": "Paid"
      }
    ],
    "seed": [
      {
        "id": 1,
        "invoice_no": "SW-INV-701",
        "customer_name": "Mrs. Kavita Shah",
        "net_gold_gm": 42.1,
        "grand_total": 368400,
        "status": "Paid"
      },
      {
        "id": 2,
        "invoice_no": "SW-INV-702",
        "customer_name": "Mr. Deepak Patel",
        "net_gold_gm": 18.5,
        "grand_total": 162900,
        "status": "Paid"
      }
    ]
  },
  {
    "key": "schemes",
    "label": "Gold Saving Schemes",
    "singular": "Scheme Account",
    "endpoint": "/api/schemes",
    "fields": [
      {
        "name": "scheme_no",
        "label": "Account #",
        "type": "text",
        "primary": true
      },
      {
        "name": "customer_name",
        "label": "Subscriber",
        "type": "text",
        "primary": true
      },
      {
        "name": "monthly_emi",
        "label": "Monthly EMI (INR)",
        "type": "number"
      },
      {
        "name": "paid_months",
        "label": "Months Paid",
        "type": "number"
      },
      {
        "name": "status",
        "label": "Status",
        "type": "select",
        "options": [
          "Active",
          "Completed",
          "Overdue"
        ],
        "default": "Active"
      }
    ],
    "seed": [
      {
        "id": 1,
        "scheme_no": "GSP-1101",
        "customer_name": "Neha Deshpande",
        "monthly_emi": 10000,
        "paid_months": 9,
        "status": "Active"
      },
      {
        "id": 2,
        "scheme_no": "GSP-1102",
        "customer_name": "Alok Verma",
        "monthly_emi": 25000,
        "paid_months": 11,
        "status": "Completed"
      }
    ]
  }
];
