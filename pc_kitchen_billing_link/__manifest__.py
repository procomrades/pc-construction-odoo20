{
    'name': 'Kitchen Runs on a Contract BoQ (المطابخ على جدول الكميات)',
    'summary': 'Price a configured kitchen run as a construction contract '
               'BoQ item, and refuse a run attached to two documents',
    'author': 'Pro Comrades',
    'website': 'https://www.procomrades.com',
    'category': 'Manufacturing',
    'version': '20.0.1.1.0',
    'depends': [
        'pc_kitchen_cabinet',
        'pc_construction_billing',
        # For `order_id`: the guard that refuses a run attached to both a
        # quotation and a BoQ item needs both fields to exist, and the
        # quotation module owns one of them.
        'pc_kitchen_quotation',
    ],
    'data': [
        'security/ir.access.csv',
        'views/kitchen_run_views.xml',
        'views/contract_views.xml',
    ],
    'license': 'LGPL-3',
    'installable': True,
}
