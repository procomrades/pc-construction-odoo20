{
    'name': 'Kitchen Cabinets (خزائن المطابخ)',
    'summary': 'Cabinet types whose panel rows are arithmetic, and the runs '
               'and configured cabinets derived from them',
    'author': 'Pro Comrades',
    'website': 'https://www.procomrades.com',
    'category': 'Manufacturing',
    'version': '20.0.2.2.0',
    'depends': ['pc_kitchen_catalog', 'project'],
    'data': [
        'security/ir.access.csv',
        'data/kitchen_run_sequence.xml',
        'data/cabinet_types.xml',
        'views/cabinet_type_views.xml',
        'views/cabinet_views.xml',
        'views/run_views.xml',
        'report/kitchen_spec_sheet.xml',
        'report/kitchen_spec_sheet_reports.xml',
        'views/menus.xml',
    ],
    'license': 'LGPL-3',
    'installable': True,
}
