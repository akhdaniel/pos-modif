# -*- coding: utf-8 -*-
from odoo import fields, models


class ResConfigSettings(models.TransientModel):
    """The prefix pos_ lets Odoo save the value to the selected pos.config"""
    _inherit = 'res.config.settings'

    pos_is_display_stock = fields.Boolean(
        related="pos_config_id.is_display_stock", readonly=False)
    pos_is_restrict_product = fields.Boolean(
        related="pos_config_id.is_restrict_product", readonly=False)
    pos_stock_type = fields.Selection(
        related="pos_config_id.stock_type", readonly=False)
