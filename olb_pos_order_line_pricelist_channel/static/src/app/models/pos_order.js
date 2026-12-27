import { patch } from "@web/core/utils/patch";
import { PosOrder } from "@point_of_sale/app/models/pos_order";

patch(PosOrder.prototype, {
    /**
     * A pricelist that sells only its products is offered for a line only
     * when it sells the product of the line, with the same rules the product
     * screen follows (POS Pricelist Channel).
     */
    getLinePricelists(line) {
        return super.getLinePricelists(...arguments).filter((pricelist) => {
            const checker = this.pricelistChannelChecker(pricelist);
            return !checker || checker.sellsVariant(line.product_id);
        });
    },
});
