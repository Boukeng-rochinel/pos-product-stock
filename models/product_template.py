# Nashtech odoo Consulting


from odoo import api, fields, models


class ProductTemplate(models.Model):
    """inherit product.template to add field."""
    _inherit = ["product.template"]

    deny = fields.Integer(string="Deny POS Order", default=0,
                          help="Set a limit so that you can deny POS Order")

    @api.model
    def _load_pos_data_fields(self, config_id):
        """Returns the fields to be loaded for POS data."""
        result = super()._load_pos_data_fields(config_id)
        result += ['qty_available', 'incoming_qty', 'outgoing_qty', 'deny']
        return result

class ProductProduct(models.Model):
    """inherit product.product to load field in pos."""
    _name = 'product.product'
    _inherit = ['product.product','pos.load.mixin']

    @api.model
    def _load_pos_data_fields(self, config_id):
        """Returns the fields to be loaded for POS data."""
        result = super()._load_pos_data_fields(config_id)
        result += ['qty_available','incoming_qty','outgoing_qty','deny']
        return result
