# -*- coding: utf-8 -*-
from odoo import api, fields, models


class PosConfig(models.Model):
    """Inherited pos config for uploading logo image"""
    _inherit = 'pos.config'

    image = fields.Binary(string='Logo', help="Logo shown in the POS screen and receipt")
    logo_option = fields.Selection(
        selection=[
            ('pos', 'Show POS Logo Only'),
            ('company', 'Show Company Logo Only'),
            ('both', 'Show Both POS and Company Logos')],
        string="Receipt Logo Option",
        default='company',
        help="Choose which logo(s) to display on the printed POS receipt.")

    @api.model
    def _load_pos_data_read(self, records, config):
        """The browser fetches the logo from /web/image, so only tell it
        whether a logo exists instead of sending the whole file."""
        read_records = super()._load_pos_data_read(records, config)
        for record in read_records:
            record['image'] = bool(record.get('image'))
        return read_records
