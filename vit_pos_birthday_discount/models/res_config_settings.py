from odoo import fields, models


class ResConfigSettings(models.TransientModel):
    _inherit = 'res.config.settings'

    pos_birthday_discount = fields.Boolean(related='pos_config_id.birthday_discount', readonly=False)
    pos_discount = fields.Float(related='pos_config_id.discount', readonly=False)
    pos_first_order = fields.Boolean(related='pos_config_id.first_order', readonly=False)
