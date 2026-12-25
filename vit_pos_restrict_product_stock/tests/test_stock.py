from odoo.tests import TransactionCase, tagged


@tagged('post_install', '-at_install')
class TestStock(TransactionCase):

    def test_only_own_warehouse(self):
        config = self.env['pos.config'].create({'name': 'Test'})
        other = self.env['stock.warehouse'].create({'name': 'Other', 'code': 'OTH'})
        product = self.env['product.product'].create({
            'name': 'Kopi', 'type': 'consu', 'is_storable': True, 'available_in_pos': True})
        for warehouse, qty in ((config.warehouse_id, 5), (other, 100)):
            self.env['stock.quant']._update_available_quantity(product, warehouse.lot_stock_id, qty)
        tmpl = product.product_tmpl_id
        stock = config.get_pos_stock(tmpl.ids)
        self.assertEqual(stock['product.template'][0]['qty_available'], 5)
        self.assertEqual(stock['product.product'][0]['qty_available'], 5)
        self.assertEqual(tmpl._load_pos_data_read(tmpl, config)[0]['qty_available'], 5)
