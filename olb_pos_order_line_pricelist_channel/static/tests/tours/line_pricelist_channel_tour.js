import * as Chrome from "@point_of_sale/../tests/pos/tours/utils/chrome_util";
import * as Dialog from "@point_of_sale/../tests/generic_helpers/dialog_util";
import * as PaymentScreen from "@point_of_sale/../tests/pos/tours/utils/payment_screen_util";
import * as ProductScreen from "@point_of_sale/../tests/pos/tours/utils/product_screen_util";
import * as ReceiptScreen from "@point_of_sale/../tests/pos/tours/utils/receipt_screen_util";
import { negate } from "@point_of_sale/../tests/generic_helpers/utils";
import { registry } from "@web/core/registry";

function openLinePricelist() {
    return {
        content: "open the pricelists of the selected line",
        trigger: ".control-buttons button.o_line_pricelist_button",
        run: "click",
    };
}

function offered(name) {
    return {
        content: `'${name}' is offered`,
        trigger: `.o_line_pricelist_dialog .o_line_pricelist_option:contains("${name}")`,
    };
}

function notOffered(name) {
    return {
        content: `'${name}' is not offered`,
        trigger: `.o_line_pricelist_dialog:not(:has(.o_line_pricelist_option:contains("${name}")))`,
    };
}

registry.category("web_tour.tours").add("pos_order_line_pricelist_channel_tour", {
    steps: () =>
        [
            Chrome.startPoS(),
            Dialog.confirm("Open Register"),
            // The saw is not in the hammer-only pricelist.
            ProductScreen.clickDisplayedProduct("LPC Saw", true, "1", "50.00"),
            openLinePricelist(),
            offered("LPC Retail"),
            offered("LPC Dealer"),
            notOffered("LPC Hammers"),
            {
                content: "close the comparison",
                trigger: ".o_line_pricelist_dialog .btn-close",
                run: "click",
            },
            // The hammer is.
            ProductScreen.clickDisplayedProduct("LPC Hammer", true, "1", "100.00"),
            openLinePricelist(),
            offered("LPC Dealer"),
            offered("LPC Hammers"),
            {
                content: "choose the hammer-only pricelist",
                trigger: `.o_line_pricelist_dialog .o_line_pricelist_option:contains("LPC Hammers")`,
                run: "click",
            },
            ProductScreen.selectedOrderlineHas("LPC Hammer", "1", "90.00"),
            ProductScreen.totalAmountIs("140.00"),
            ProductScreen.clickPayButton(),
            PaymentScreen.clickPaymentMethod("Bank"),
            PaymentScreen.clickValidate(),
            ReceiptScreen.isShown(),
            {
                content: "the order went through",
                trigger: negate(".modal .modal-title:contains('cannot be paid')"),
            },
            ReceiptScreen.clickNextOrder(),
        ].flat(),
});
