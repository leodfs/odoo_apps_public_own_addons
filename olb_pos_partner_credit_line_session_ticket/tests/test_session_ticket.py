from odoo.tests import tagged

from odoo.addons.olb_pos_partner_credit_line_settle_due.tests.common import PosCreditLineSettleCommon


@tagged("post_install", "-at_install")
class TestCreditLineSessionTicket(PosCreditLineSettleCommon):

    def test_collections_on_the_session_ticket(self):
        self.config.enable_session_report_ticket = True
        invoice = self._backend_invoice(7.0)
        self.open_new_session()
        self._sync(self._settle_data(invoice, 5.0), user=self.cashier)
        self.pos_session.action_pos_session_closing_control()
        data = self.pos_session._get_session_report_ticket_data()
        self.assertEqual(len(data["credit_collections"]), 1)
        self.assertEqual(data["credit_collections"][0]["document"], invoice.display_name)
        self.assertEqual(data["credit_collections_total"], 5.0)
        report = self.env["ir.actions.report"]._render_qweb_html(
            "olb_pos_session_report_ticket.action_pos_session_report_ticket", self.pos_session.ids)[0].decode()
        self.assertIn("CREDIT COLLECTIONS", report)
        self.assertIn(invoice.name, report)
        self.assertIn(self.bank_pm1.name.upper(), report)
