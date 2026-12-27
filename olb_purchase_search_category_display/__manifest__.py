{
    "name": "Purchase Search Category Display",
    "version": "19.0.1.0.1",
    "author": "Olbrix",
    "company": "Olbrix",
    "maintainer": "Olbrix",
    "support": "l30dfs@gmail.com",
    "summary": "Show and search the product category (or brand) in the "
    "product search of the purchase order lines",
    "description": """
Purchase Search Category Display
================================

Enables *Product Search Category Display* on the requests for quotation and
purchase orders.

* **Category in the dropdown**: the product search of the order lines (the
  list and the line form) shows the internal reference, the name and the
  category of each product. The names and codes of the vendor are kept.

* **Search by category**: the same search finds the products by their
  category and by several words in any order, and still by the product code
  and name of the vendor.

* **Nothing else changes**: the description of the order line, the vendor
  bill and the documents keep Odoo's product name.

Installed automatically with Purchase and *Product Search Category Display*.
The options are in the *Product Search* block of the general settings.
""",
    "category": "Inventory/Purchase",
    "depends": [
        # Odoo Community
        "purchase",
        # Olbrix
        "olb_product_search_category_display",
    ],
    "module_type": "official",
    "application": False,
    "images": [
        "static/description/banner.png",
        "static/description/icon.png",
    ],
    "installable": True,
    "auto_install": True,
    "license": "LGPL-3",
}
