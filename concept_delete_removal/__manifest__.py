{
    'name': 'Dynamic Delete Permission Removal',
    'version': '17.0.1.0.0',
    'category': 'Extra Tools',
    'summary': 'Selectively remove delete permissions from models via UI configuration',
    'description': """
        This module allows administrators to select Odoo models where the 'Delete' 
        action should be removed from List and Form views.
        
        Go to Settings -> Technical -> Delete Removal Configuration to manage.
    """,
    'author': 'Concept Solutions',
    'website': 'https://www.csloman.com',
    'license': 'OPL-1',
    'price': 5.0,
    'currency': 'USD',
    'depends': [
        'base', 'web'
    ],
    'data': [
        'security/ir.model.access.csv',
        'views/delete_removal_config_views.xml',
    ],
    'images': ['static/description/banner.gif'],
    'post_init_hook': 'post_init_hook',
    'installable': True,
    'application': False,
    'auto_install': False,
}
