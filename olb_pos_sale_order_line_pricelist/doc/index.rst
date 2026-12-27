=============================
POS Sale Order Line Pricelist
=============================

Bridge between *Sale Order Line Pricelist* and *POS Order Line Pricelist*:
the lines of the point of sale join **Sales > Reporting > Sales** with their
line pricelist, so that **Group By > Line Pricelist** counts the sales of the
quotations and of the registers together.

A quotation settled at the register keeps the pricelist of each line: every
point of sale line that comes from a sales line without a pricelist of its own
takes the line pricelist of that sales line.

It is free, but Odoo Apps does not download it with the modules it links:
download it together with them. Once it is among your modules, it installs by
itself when both modules and *pos_sale* are installed. It has no configuration.
