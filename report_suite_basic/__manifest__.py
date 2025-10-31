{
    'name': "Report Suite Basic",
    'summary': "Reusable PDF/QWeb report templates for Sales, Purchase, Delivery, and Invoice",
    'description': """
Generic, reusable report suite:
- External layout (header/footer) driven by company data (no hard-coded info)
- Sale, Purchase, Delivery, and Invoice report templates
- Optional paperformat
- Toggles in Settings to enable/disable each template
""",
    'author': "Nathanael Lee",
    'website': "",
    'category': 'Reporting',
    'version': '18.0.1.0.0',
    'license': 'LGPL-3',
    'depends': [
        'sale',
        'purchase',
        'product',
        'mail',
        'account',
        'stock',
    ],
    'data': [
        'views/res_config_settings_views.xml',
        'reports/sale_report_templates.xml',
        'reports/purchase_report_templates.xml',
        'reports/account_report_templates.xml',
        'reports/delivery_report_templates.xml',
        'reports/report_paperformats.xml',
        'reports/report_layouts.xml',
    ],
    'installable': True,
    'application': False,
}