{
    'name': 'Create Sales Order From POS',
    'version': '19.0.1.0.0',
    'category': 'Sales/Point of Sale',
    'summary': 'Create sale order from pos screen and view the sales order created from pos',
    'author': 'vitraining',
    'website': 'http://vitraining.com',
    'depends': ['sale_management', 'pos_sale'],
    'data': [
        'views/res_config_settings.xml',
        'views/sale_order_views.xml',
    ],
    'assets': {
        'point_of_sale._assets_pos': [
            'vit_create_so_from_pos/static/src/app/control_buttons/control_buttons.xml',
            'vit_create_so_from_pos/static/src/app/control_buttons/control_buttons.js',
            'vit_create_so_from_pos/static/src/overrides/models/pos_store.js',
        ],
    },
    'application': True,
    'installable': True,
    'auto_install': False,
    'license': 'OPL-1',
}
