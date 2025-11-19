# -*- coding: utf-8 -*-
from odoo import fields, models


class PosConfig(models.Model):
    """Inherited pos config for uploading logo image"""
    _inherit = 'pos.config'

    image = fields.Binary(string='Image', help="Set logo image for viewing it"
                                               "in POS Screen and Receipt")
    logo_option = fields.Selection(
        selection=[
            ('pos', 'Show POS Logo Only'),
            ('company', 'Show Company Logo Only'),
            ('both', 'Show Both POS and Company Logos')],
        string="Receipt Logo Option",
        default='pos',
        help="Choose which logo(s) to display on the printed POS receipt.")
