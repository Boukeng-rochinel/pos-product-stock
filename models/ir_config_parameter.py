# Nashtech odoo Consulting


from odoo import  api, models


class IrConfigParameter(models.Model):
    """Inherits model "stock.quant to load pos data"""
    _name = 'ir.config_parameter'
    _inherit = ['ir.config_parameter','pos.load.mixin']

    @api.model
    def _load_pos_data_fields(self, config_id):
        """Returns the list of fields to be loaded for POS data."""
        return ['key', 'value']
