import { patch } from "@web/core/utils/patch";
import { PosOrderline } from "@point_of_sale/app/models/pos_order_line";

patch(PosOrderline.prototype, {
    /** A line priced with a pricelist of its own (or of its combo) takes the
     * minimum of that pricelist, as on the server. */
    getMinPricePricelist() {
        return this.effectivePricelist || super.getMinPricePricelist(...arguments);
    },
});
