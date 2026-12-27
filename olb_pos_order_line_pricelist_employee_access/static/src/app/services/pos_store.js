import { patch } from "@web/core/utils/patch";
import { PosStore } from "@point_of_sale/app/services/pos_store";

patch(PosStore.prototype, {
    /** Choosing the pricelist of a line changes its price: it needs the access. */
    canChooseLinePricelist() {
        return super.canChooseLinePricelist(...arguments) && this.cashierHasAccess("pos_access_change_price");
    },
});
