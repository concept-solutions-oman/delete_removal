from odoo import models, api
from lxml import etree

class BaseModel(models.AbstractModel):
    _inherit = 'base'

    @api.model
    def get_view(self, view_id=None, view_type='form', **options):
        """
        Dynamically inject delete="0" into the view architecture if the model
        is configured for delete removal.
        """
        res = super().get_view(view_id=view_id, view_type=view_type, **options)
        
        # Skip for transient models (like res.config.settings) to avoid issues with dynamic views
        if self._transient or self._name == 'res.config.settings':
            return res

        # We only care about form and tree (list) views for delete removal
        if view_type in ['form', 'tree', 'list']:
            # Use sudo() to ensure the check works for all users
            config = self.env['delete.removal.config'].sudo().search([
                ('model_id.model', '=', self._name)
            ], limit=1)
            
            if config:
                # Parse the XML architecture
                arch = res.get('arch')
                if arch:
                    doc = etree.fromstring(arch)
                    # Set delete="0" on the root node
                    doc.set('delete', '0')
                    # Update the arch in the response
                    res['arch'] = etree.tostring(doc, encoding='unicode')
        
        return res
