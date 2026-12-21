{
    "name": "POS Session Delivery",
    "version": "19.0.1.0.0",
    "author": "Olbrix",
    "company": "Olbrix",
    "maintainer": "Olbrix",
    "support": "l30dfs@gmail.com",
    "summary": "Which delivery of the session takes the goods of each order "
    "when the point of sale groups its deliveries at closing",
    "description": """
POS Session Delivery
====================

Technical base. When the stock of the point of sale is updated at closing,
Odoo groups the goods of the orders of a session in one delivery per
destination, without linking them to their orders. The modules that follow
an order to its delivery (and back) need to know which one took its goods.

* **As Point of Sale decides it** (``pos.session._create_picking_at_end_of_session``):
  not the orders to ship later nor those with a delivery of their own; one
  delivery per destination: the customer location of the customer, else the
  destination of the operation type of the point of sale.

* **Both ways**: ``pos.order._get_pos_session_deliveries()`` gives the
  deliveries of the session that took the goods of the orders;
  ``stock.picking._get_pos_session_delivery_orders()`` the orders whose goods
  a delivery of the session took. A return of the session (goods coming back)
  takes none.

No menu nor setting: the modules that depend on it use it.
""",
    "category": "Sales/Point of Sale",
    "depends": [
        # Odoo Community
        "point_of_sale",
    ],
    "module_type": "official",
    "application": False,
    "images": [
        "static/description/banner.png",
        "static/description/icon.png",
    ],
    "installable": True,
    "auto_install": False,
    # Free and open source (LGPL-3): a base for proprietary and AGPL-3 modules alike
    "license": "LGPL-3",
}
