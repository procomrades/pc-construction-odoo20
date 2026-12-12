{
    'name': 'Kitchen Catalogue (كتالوج المطابخ)',
    'summary': 'The house construction standard, and the boards and edge bands '
               'a kitchen is built from',
    'author': 'Pro Comrades',
    'website': 'https://www.procomrades.com',
    'category': 'Manufacturing',
    'version': '20.0.1.2.0',
    'depends': ['pc_kw_base', 'stock'],
    'data': [
        'security/kitchen_groups.xml',
        'security/ir.access.csv',
        'data/construction_standard.xml',
        'data/materials.xml',
        'views/construction_standard_views.xml',
        'views/product_views.xml',
        # last: a menu can only point at an action that is already loaded.
        'views/menus.xml',
    ],
    'license': 'LGPL-3',
    'installable': True,
}
