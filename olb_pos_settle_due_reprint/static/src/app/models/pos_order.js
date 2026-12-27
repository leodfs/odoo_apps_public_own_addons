import { PosOrder } from "@point_of_sale/app/models/pos_order";
import { patch } from "@web/core/utils/patch";

patch(PosOrder.prototype, {
    /**
     * An order without tracking number (a settlement brought from 18.0) has
     * no number of its own: Odoo would print "false" in the order list.
     */
    get floatingOrderName() {
        if (!this.floating_order_name && !this.tracking_number) {
            return this.pos_reference || "";
        }
        return super.floatingOrderName;
    },
});
