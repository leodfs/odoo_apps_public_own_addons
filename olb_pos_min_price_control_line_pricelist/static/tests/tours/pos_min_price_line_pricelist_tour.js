import * as Chrome from "@point_of_sale/../tests/pos/tours/utils/chrome_util";
import * as Dialog from "@point_of_sale/../tests/generic_helpers/dialog_util";
import * as PaymentScreen from "@point_of_sale/../tests/pos/tours/utils/payment_screen_util";
import * as ProductScreen from "@point_of_sale/../tests/pos/tours/utils/product_screen_util";
import * as ReceiptScreen from "@point_of_sale/../tests/pos/tours/utils/receipt_screen_util";
import { negate } from "@point_of_sale/../tests/generic_helpers/utils";
import { registry } from "@web/core/registry";

// Data of the Python test: Desk Pad has a minimum of 130 with the pricelist
// of the order and of 140 with MP Wholesale; the point of sale is restrictive.
registry.category("web_tour.tours").add("pos_min_price_line_pricelist_tour", {
    steps: () =>
        [
            Chrome.startPoS(),
            Dialog.confirm("Open Register"),
            ProductScreen.clickDisplayedProduct("Desk Pad"),
            {
                content: "open the pricelists of the line",
                trigger: ".control-buttons button.o_line_pricelist_button",
                run: "click",
            },
            {
                content: "choose MP Wholesale",
                trigger: `.o_line_pricelist_dialog .o_line_pricelist_option:contains("MP Wholesale")`,
                run: "click",
            },
            {
                content: "At the price of its pricelist the line is fine",
                trigger: negate(".orderline .pos-min-price-below"),
            },
            // 5 %: 133, above the 130 of the order, below the 140 of the line
            ProductScreen.clickNumpad("%"),
            ProductScreen.clickNumpad("5"),
            {
                content: "The line shows the minimum of its own pricelist",
                trigger: ".orderline .pos-min-price-below:contains(140)",
            },
            ProductScreen.clickPayButton(),
            PaymentScreen.clickPaymentMethod("Bank"),
            PaymentScreen.clickValidate(),
            {
                content: "The order cannot be paid below the minimum of the line pricelist",
                trigger: ".modal .pos-min-price-row:contains(Desk Pad):contains(140.00)",
            },
            {
                content: "Clicking the line goes to it",
                trigger: ".modal .pos-min-price-row:contains(Desk Pad)",
                run: "click",
            },
            ProductScreen.isShown(),
            ProductScreen.selectedOrderlineHas("Desk Pad"),
            ProductScreen.clickNumpad("%"),
            ProductScreen.clickNumpad("⌫"),
            {
                trigger: negate(".orderline .pos-min-price-below"),
            },
            ProductScreen.clickPayButton(),
            PaymentScreen.clickPaymentlineDelButton("Bank", "133.00"),
            PaymentScreen.clickPaymentMethod("Bank"),
            PaymentScreen.clickValidate(),
            ReceiptScreen.isShown(),
        ].flat(),
});
