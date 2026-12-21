====================
POS Session Delivery
====================

Technical base: which delivery of the session took the goods of each order
when the point of sale updates the stock at closing.

When the stock of the point of sale is updated at closing, Odoo groups the
goods of the orders of a session in one delivery per destination, without
linking them to their orders. This module answers, as Point of Sale decides
it (``pos.session._create_picking_at_end_of_session``):

* not the orders to ship later nor those with a delivery of their own;
* one delivery per destination: the customer location of the customer, else
  the destination of the operation type of the point of sale;
* a return of the session (goods coming back) takes none.

Usage
=====

For developers:

* ``pos.order._get_pos_session_deliveries()``: the deliveries of the session
  that took the goods of the orders.
* ``stock.picking._get_pos_session_delivery_orders()``: the orders whose
  goods a delivery of the session took.
* ``pos.order._pos_session_delivery_destination()`` and
  ``pos.order._goes_in_pos_session_delivery()``: the rule itself.

Used by *POS Stock Restrict* (button *Sold Without Stock* of a delivery) and
*POS Stock No Negative Available* (button *Forced Moves* of an order).

No menu nor setting.

License
=======

LGPL-3. Free.

Support
=======

Write to l30dfs@gmail.com with your Odoo version and a
screenshot of the issue.
