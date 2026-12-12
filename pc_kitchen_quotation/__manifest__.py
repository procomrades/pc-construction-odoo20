{
    'name': 'Kitchen Quotations (عروض أسعار المطابخ)',
    'summary': 'Quote a configured kitchen run on a sale order, one line per '
               'cabinet',
    'author': 'Pro Comrades',
    'website': 'https://www.procomrades.com',
    'category': 'Sales',
    'version': '20.0.1.2.0',
    'depends': ['pc_kitchen_cabinet', 'sale_management'],
    'data': [
        'security/ir.access.csv',
        'views/sale_order_views.xml',
        'views/kitchen_run_views.xml',
    ],
    'license': 'LGPL-3',
    'installable': True,
}
