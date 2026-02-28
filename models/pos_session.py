# Nashtech odoo Consulting


from odoo import api, models


class PosSession(models.Model):
    """inherit pos.session to add fields and modules in session."""
    _inherit = 'pos.session'


    @api.model
    def _load_pos_data_models(self, config_id):
        """Extend the list of models to be loaded in the POS session."""
        models = super()._load_pos_data_models(config_id)
        return models + ['res.config.settings','stock.quant','stock.move.line','ir.config_parameter']
