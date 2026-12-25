from datetime import datetime, time

import pytz

from odoo import fields, models


class PosConfig(models.Model):
    _inherit = 'pos.config'

    birthday_discount = fields.Boolean(
        string="Birthday Discount", help="Give a discount to customers on their birthday")
    discount = fields.Float(string="Discount", help="Percentage of birthday discount")
    first_order = fields.Boolean(
        string="Only Apply the discount on the first order on Birthday")

    def check_pos_order(self, partner_id):
        """Tell the POS whether this customer gets the birthday discount now."""
        self.ensure_one()
        partner = self.env['res.partner'].browse(partner_id)
        today = fields.Date.context_today(self)
        birthdate = partner.birthdate
        if not self.birthday_discount or not birthdate:
            return False
        if (birthdate.day, birthdate.month) != (today.day, today.month):
            return False
        if not self.first_order:
            return True
        # date_order is stored in UTC, so convert the start of the local day.
        tz = pytz.timezone(self.env.context.get('tz') or self.env.user.tz or 'UTC')
        day_start = tz.localize(datetime.combine(today, time.min))
        return not self.env['pos.order'].search_count([
            ('partner_id', '=', partner.id),
            ('state', 'not in', ('draft', 'cancel')),
            ('date_order', '>=', day_start.astimezone(pytz.utc).replace(tzinfo=None)),
        ], limit=1)
