{
    'name': 'Create Sales Order From POS',
    'version': '18.0.0.1',
    'category': 'Sales/Point of Sale',
    'summary': 'Create sale order from pos screen and view the sales order created fom pos',
    'author': 'vitraining',
    'description': '''
    ''',
    'website': 'http://vitraining.com',
    'depends': ['point_of_sale', 'sale_management','web','pos_sale'],
    "data": ['views/res_config_settings.xml'],
    'assets': {
        'point_of_sale._assets_pos': [
            "/vit_create_so_from_pos/static/src/app/control_buttons/control_buttons.xml",
            "/vit_create_so_from_pos/static/src/app/control_buttons/control_buttons.js",
            "/vit_create_so_from_pos/static/src/overrides/models/pos_store.js",
        ],
    },
    'application': True,
    'installable': True,
    'auto_install': False,
    'license': 'OPL-1',
}
