from odoo import models

from .sale_order import web_cart_creation


class Website(models.Model):
    _inherit = "website"

    def _create_cart(self):
        # Odoo creates the cart as the system user: the cart is marked here,
        # in Python, not from anything a client sends.
        with web_cart_creation():
            return super()._create_cart()
