from odoo import models


class PosSession(models.Model):
    _inherit = "pos.session"

    def _get_session_report_ticket_data(self):
        # EXTENDS olb_pos_session_report_ticket: the documents collected at the
        # till, as on the closing window and the sales details report.
        data = super()._get_session_report_ticket_data()
        rows = self.order_ids.filtered(lambda o: o.state != "cancel")._credit_line_collection_rows()
        data["credit_collections"] = rows
        data["credit_collections_total"] = sum(row["amount"] for row in rows)
        return data
