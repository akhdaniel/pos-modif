from odoo import fields, models


class ResConfigSettings(models.TransientModel):
    _inherit = 'res.config.settings'

    pos_send_auto_email = fields.Boolean(related='pos_config_id.send_auto_email', readonly=False)
