from . import models
from odoo import api, SUPERUSER_ID

def post_init_hook(env):
    """
    Called after module installation. 
    Previously used to pre-populate data, now left empty per user request.
    """
    pass
