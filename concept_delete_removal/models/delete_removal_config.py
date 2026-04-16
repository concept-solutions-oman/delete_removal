from odoo import models, fields, api

class DeleteRemovalConfig(models.Model):
    _name = 'delete.removal.config'
    _description = 'Delete Removal Configuration'
    _rec_name = 'model_id'

    model_id = fields.Many2one(
        'ir.model', 
        string='Model', 
        required=True, 
        ondelete='cascade',
        help="Select the model where 'Delete' permission should be removed from views."
    )

    _sql_constraints = [
        ('model_unique', 'unique(model_id)', 'Configuration for this model already exists!')
    ]
