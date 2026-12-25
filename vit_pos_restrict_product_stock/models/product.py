# -*- coding: utf-8 -*-
from odoo import api, models

STOCK_FIELDS = ['qty_available', 'virtual_available']


class ProductTemplate(models.Model):
    """The product cards of the POS are product templates since Odoo 19"""
    _inherit = 'product.template'

    @api.model
    def _load_pos_data_fields(self, config):
        return super()._load_pos_data_fields(config) + STOCK_FIELDS

    @api.model
    def _load_pos_data_read(self, records, config):
        records = records.with_context(warehouse_id=config.warehouse_id.id)
        return super()._load_pos_data_read(records, config)


class ProductProduct(models.Model):
    """The lines in the cart are product variants"""
    _inherit = 'product.product'

    @api.model
    def _load_pos_data_fields(self, config):
        return super()._load_pos_data_fields(config) + STOCK_FIELDS

    @api.model
    def _load_pos_data_read(self, records, config):
        records = records.with_context(warehouse_id=config.warehouse_id.id)
        return super()._load_pos_data_read(records, config)
