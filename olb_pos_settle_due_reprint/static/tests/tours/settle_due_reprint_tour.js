import * as Chrome from "@point_of_sale/../tests/pos/tours/utils/chrome_util";
import * as TicketScreen from "@point_of_sale/../tests/pos/tours/utils/ticket_screen_util";
import { registry } from "@web/core/registry";

registry.category("web_tour.tours").add("olb_pos_settle_due_reprint.ReprintLineLessOrder", {
    steps: () =>
        [
            Chrome.startPoS(),
            {
                content: "open the register",
                trigger: ".modal .modal-footer .btn-primary",
                run: "click",
            },
            Chrome.clickOrders(),
            // Paid orders, whatever the language of the cashier: the last
            // option of the filter.
            {
                content: "open the filter",
                trigger: ".pos-search-bar .filter",
                run: "click",
            },
            {
                content: "choose the paid orders",
                trigger: ".pos-search-bar .filter ul li:last-child",
                run: "click",
            },
            {
                content: "the list shows what was paid, not a total of zero",
                trigger: ".ticket-screen .order-row:contains('Settled Customer'):contains('50.00')",
            },
            {
                content: "an order brought from 18.0 has no number: never 'false'",
                trigger: ".ticket-screen .order-row:contains('Settled Customer'):not(:contains('false'))",
            },
            TicketScreen.selectOrder("Settled Customer"),
            {
                content: "the order is shown instead of the placeholder",
                trigger: ".o_pos_settle_due_reprint:contains('Settled Customer')",
            },
            {
                content: "with the amount paid",
                trigger: ".o_pos_settle_due_reprint .fs-4:contains('50.00')",
            },
            {
                content: "print the receipt again",
                trigger: ".o_pos_settle_due_reprint .o_pos_settle_due_print",
                run: "click",
            },
            {
                content: "the printing is over",
                trigger: ".o_pos_settle_due_reprint .o_pos_settle_due_print .fa-print",
            },
            {
                content: "the details open the order",
                trigger: ".o_pos_settle_due_reprint .edit-order-payment",
                run: "click",
            },
            {
                content: "the order form shows its payment",
                trigger: ".modal .o_form_view",
            },
        ].flat(),
});
