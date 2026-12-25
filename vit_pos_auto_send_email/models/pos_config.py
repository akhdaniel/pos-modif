from odoo import fields, models


class PosConfig(models.Model):
    _inherit = 'pos.config'

    send_auto_email = fields.Boolean(
        string="Auto Send Email",
        help="Send the receipt to the customer's email when the order is paid")
