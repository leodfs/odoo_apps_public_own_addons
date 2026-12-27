{
    "name": "Sale Search Category Display",
    "version": "19.0.1.0.1",
    "author": "Olbrix",
    "company": "Olbrix",
    "maintainer": "Olbrix",
    "support": "l30dfs@gmail.com",
    "summary": "Show and search the product category (or brand) in the "
    "product search of the sales order lines",
    "description": """
Sale Search Category Display
============================

Enables *Product Search Category Display* on the sales quotations and orders.

* **Category in the dropdown**: the product search of the order lines (the
  product and the product variant columns, and the line form) shows the
  internal reference, the name and the category of each product.

* **Search by category**: the same search finds the products by their
  category and by several words in any order.

* **Nothing else changes**: the description of the order line, the invoice
  and the electronic documents keep Odoo's product name.

Installed automatically with Sales and *Product Search Category Display*. The
options are in the *Product Search* block of the general settings.
""",
    "category": "Sales/Sales",
    "depends": [
        # Odoo Community
        "sale",
        # Olbrix
        "olb_product_search_category_display",
    ],
    "images": [
        "static/description/banner.png",
        "static/description/icon.png",
    ],
    "assets": {
        "web.assets_tests": [
            "olb_sale_search_category_display/static/tests/tours/**/*",
        ],
    },
    "module_type": "official",
    "application": False,
    "installable": True,
    "auto_install": True,
    "license": "LGPL-3",
}
