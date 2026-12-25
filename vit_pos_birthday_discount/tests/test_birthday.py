from freezegun import freeze_time

from odoo.tests import TransactionCase, tagged


@tagged('post_install', '-at_install')
class TestBirthday(TransactionCase):

    def setUp(self):
        super().setUp()
        self.env.user.tz = 'Asia/Jakarta'
        self.env = self.env(context=dict(self.env.context, tz='Asia/Jakarta'))
        self.config = self.env['pos.config'].create({
            'name': 'Test', 'birthday_discount': True, 'discount': 0.1})
        self.partner = self.env['res.partner'].create({'name': 'Firda', 'birthdate': '1995-05-10'})

    def _order(self, date_order):
        session = self.env['pos.session'].create({'config_id': self.config.id, 'user_id': self.env.uid})
        self.env['pos.order'].create({
            'session_id': session.id, 'partner_id': self.partner.id, 'date_order': date_order, 'state': 'paid',
            'amount_tax': 0, 'amount_total': 0, 'amount_paid': 0, 'amount_return': 0})

    def test_birthday_uses_local_date(self):
        with freeze_time('2026-05-09 20:00:00'):  # 03:00 on May 10 in Jakarta
            self.assertTrue(self.config.check_pos_order(self.partner.id))
        with freeze_time('2026-05-10 20:00:00'):  # already May 11 in Jakarta
            self.assertFalse(self.config.check_pos_order(self.partner.id))

    def test_first_order_only(self):
        self.config.first_order = True
        self._order('2026-05-09 16:00:00')  # 23:00 the day before
        with freeze_time('2026-05-10 03:00:00'):
            self.assertTrue(self.config.check_pos_order(self.partner.id))

    def test_second_order(self):
        self.config.first_order = True
        self._order('2026-05-09 18:00:00')  # 01:00 on the birthday
        with freeze_time('2026-05-10 03:00:00'):
            self.assertFalse(self.config.check_pos_order(self.partner.id))
            self.config.first_order = False
            self.assertTrue(self.config.check_pos_order(self.partner.id))

    def test_disabled_or_unknown(self):
        with freeze_time('2026-05-10 03:00:00'):
            self.partner.birthdate = False
            self.assertFalse(self.config.check_pos_order(self.partner.id))
            self.partner.birthdate = '1995-05-10'
            self.config.birthday_discount = False
            self.assertFalse(self.config.check_pos_order(self.partner.id))
