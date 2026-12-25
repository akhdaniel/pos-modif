from odoo.exceptions import UserError
from odoo.tests import TransactionCase, tagged


@tagged('post_install', '-at_install')
class TestCreateSO(TransactionCase):

    def test_create(self):
        partner = self.env['res.partner'].create({'name': 'Firda'})
        product = self.env['product.product'].create({'name': 'Kopi', 'list_price': 100, 'taxes_id': False})
        result = self.env['sale.order'].create_saleorder_from_pos({
            'partner_id': partner.id,
            'lines': [
                {'product_id': product.id, 'quantity': 2, 'price_unit': 90, 'discount': 10},
                {'product_id': product.id, 'quantity': 1, 'price_unit': 100},
            ]})
        order = self.env['sale.order'].browse(result['id'])
        self.assertEqual(order.name, result['name'])
        self.assertEqual(order.state, 'draft')
        self.assertTrue(order.is_pos_created)
        self.assertEqual(order.amount_untaxed, 262)

    def test_incomplete(self):
        with self.assertRaises(UserError):
            self.env['sale.order'].create_saleorder_from_pos({'partner_id': 1, 'lines': []})
