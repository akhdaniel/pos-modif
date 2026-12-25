# -*- coding: utf-8 -*-
from odoo import fields, models


class PosConfig(models.Model):
    """Inherited pos configuration for the stock display and restriction"""
    _inherit = 'pos.config'

    is_display_stock = fields.Boolean(
        string="Display Stock in POS",
        help="Enable if you want to show quantity of products")
    is_restrict_product = fields.Boolean(
        string="Restrict Product Out of Stock in POS",
        help="Enable if you want to warn the cashier about out of stock products")
    stock_type = fields.Selection(
        [('qty_on_hand', 'Qty on Hand'),
         ('virtual_qty', 'Virtual Qty'),
         ('both', 'Both')],
        required=True, default='qty_on_hand', string="Stock Type",
        help="Which quantity is displayed and used for the restriction")

    def get_pos_stock(self, product_tmpl_ids):
        """Latest stock in the warehouse of this POS."""
        self.ensure_one()
        templates = self.env['product.template'].browse(product_tmpl_ids).exists()
        templates = templates.with_context(warehouse_id=self.warehouse_id.id)
        stock_fields = ['qty_available', 'virtual_available']
        return {
            'product.template': templates.read(stock_fields),
            'product.product': templates.product_variant_ids.read(stock_fields),
        }
