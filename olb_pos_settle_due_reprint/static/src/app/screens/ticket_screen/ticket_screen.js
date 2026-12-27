import { TicketScreen } from "@point_of_sale/app/screens/ticket_screen/ticket_screen";
import { patch } from "@web/core/utils/patch";

patch(TicketScreen.prototype, {
    /**
     * A paid order without product lines has no total of its own: the list
     * shows what was paid, as its receipt does.
     */
    getTotal(order) {
        if (order.finalized && !order.lines.length) {
            const settled = this.getSettledAmount(order);
            if (settled) {
                return this.env.utils.formatCurrency(settled);
            }
        }
        return super.getTotal(...arguments);
    },
    /**
     * Odoo Enterprise records a settlement as +X on the payment method used
     * and -X on the customer account, so its amount paid is zero: what was
     * settled is the sum of the payments that are not on the customer account.
     */
    getSettledAmount(order) {
        return order.payment_ids
            .filter((payment) => payment.payment_method_id?.type !== "pay_later")
            .reduce((total, payment) => total + payment.amount, 0);
    },
});
