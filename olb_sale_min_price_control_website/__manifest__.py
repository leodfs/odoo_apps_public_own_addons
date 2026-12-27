{
    "name": "Sale Minimum Price Control - Website",
    "version": "19.0.1.0.0",
    "author": "Olbrix",
    "company": "Olbrix",
    "maintainer": "Olbrix",
    "support": "l30dfs@gmail.com",
    "summary": "Carts of the online shop are paid at the prices of the shop; "
    "the ones below the minimum are reviewed afterwards",
    "description": """
Sale Minimum Price Control - Website
====================================

Installed by itself with *Sale Minimum Price Control* and *eCommerce*.

* **Carts of the customers**: the prices of the shop come from its pricelists,
  set by the company, and the customer cannot change them. A cart opened in
  the shop is marked *Website Checkout*: its checkout is never blocked, and
  the payment confirms it as usual.
* **Reviewed afterwards**: a website order confirmed with a line below the
  minimum gets an activity for its salesperson (or the salesperson of the
  website, or the leader of its sales team), with the lines and their
  minimums, and its history lists them.
* **Changed by the company**: a user not allowed to sell below the minimum
  who changes the lines of a website order (a price, a discount, a global
  discount, a reward, a line added or taken out), or lines brought into a cart
  from an order that is not a cart of the shop, take the order out of the
  shop's prices: it is controlled like any quotation, and a cart left below
  the minimum this way cannot be paid online until it is approved (the mark
  does not come back by itself). An abandoned cart of the shop merged into
  another one keeps the prices of the shop.
""",
    "category": "Website/Website",
    "depends": [
        # Odoo Community
        "website_sale",
        # Olbrix
        "olb_sale_min_price_control",
    ],
    "images": [
        "static/description/banner.png",
        "static/description/icon.png",
    ],
    "data": [
        "views/sale_order_views.xml",
    ],
    "module_type": "official",
    "application": False,
    "installable": True,
    "auto_install": True,
    "license": "LGPL-3",
}
