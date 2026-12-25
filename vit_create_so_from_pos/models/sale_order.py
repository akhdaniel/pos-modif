# -*- coding: utf-8 -*-
from odoo import _, api, fields, models
from odoo.exceptions import UserError


class SaleOrder(models.Model):
    _inherit = 'sale.order'

    is_pos_created = fields.Boolean(string='Created from POS', readonly=True, copy=False)

    @api.model
    def create_saleorder_from_pos(self, order_details):
        """Create a quotation from the POS cart.

        :param dict order_details: partner_id, pricelist_id and lines
            (product_id, quantity, price_unit, discount)
        :return dict: id and name of the new sales order
        """
        if not order_details.get('partner_id') or not order_details.get('lines'):
            raise UserError(_("A customer and at least one product are required."))
        vals = {
            'partner_id': order_details['partner_id'],
            'is_pos_created': True,
            'order_line': [fields.Command.create({
                'product_id': line['product_id'],
                'product_uom_qty': line['quantity'],
                'price_unit': line['price_unit'],
                'discount': line.get('discount', 0.0),
            }) for line in order_details['lines']],
        }
        if order_details.get('pricelist_id'):
            vals['pricelist_id'] = order_details['pricelist_id']
        order = self.create(vals)
        return {'id': order.id, 'name': order.name}
