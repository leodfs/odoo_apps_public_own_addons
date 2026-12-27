import * as Chrome from "@point_of_sale/../tests/pos/tours/utils/chrome_util";
import * as Dialog from "@point_of_sale/../tests/generic_helpers/dialog_util";
import * as PaymentScreen from "@point_of_sale/../tests/pos/tours/utils/payment_screen_util";
import * as ProductScreen from "@point_of_sale/../tests/pos/tours/utils/product_screen_util";
import * as ReceiptScreen from "@point_of_sale/../tests/pos/tours/utils/receipt_screen_util";
import * as PosHr from "@pos_hr/../tests/tours/utils/pos_hr_helpers";
import { negate } from "@point_of_sale/../tests/generic_helpers/utils";
import { registry } from "@web/core/registry";

const BUTTON = ".control-buttons button.o_line_pricelist_button";

registry.category("web_tour.tours").add("pos_order_line_pricelist_employee_access_tour", {
    steps: () =>
        [
            Chrome.clickBtn("Open Register"),
            // Without Access Change Price: no button, and no question when
            // a product is added (asking is on).
            PosHr.login("Pos Employee2", "1234"),
            Dialog.confirm("Open Register"),
            ProductScreen.clickDisplayedProduct("LPA Hammer", true, "1", "100.00"),
            { content: "no comparison of pricelists", trigger: negate(".o_line_pricelist_dialog") },
            { content: "no line pricelist button", trigger: negate(BUTTON) },
            ProductScreen.clickControlButtonMore(),
            {
                content: "nor in the other actions",
                trigger: `.modal .control-buttons:not(:has(button.o_line_pricelist_button))`,
            },
            Dialog.cancel(),
            ProductScreen.clickPayButton(),
            PaymentScreen.clickPaymentMethod("Bank"),
            PaymentScreen.clickValidate(),
            ReceiptScreen.isShown(),
            ReceiptScreen.clickNextOrder(),
            // With it: asked on the product, as usual.
            PosHr.clickLockButton(),
            Chrome.clickBtn("Unlock Register"),
            PosHr.login("Pos Employee1", "2580"),
            ProductScreen.clickDisplayedProduct("LPA Hammer"),
            {
                content: "choose the dealer pricelist",
                trigger: `.o_line_pricelist_dialog .o_line_pricelist_option:contains("LPA Dealer")`,
                run: "click",
            },
            ProductScreen.selectedOrderlineHas("LPA Hammer", "1", "80.00"),
            { content: "the button is there", trigger: BUTTON },
            ProductScreen.clickPayButton(),
            PaymentScreen.clickPaymentMethod("Bank"),
            PaymentScreen.clickValidate(),
            ReceiptScreen.isShown(),
            ReceiptScreen.clickNextOrder(),
        ].flat(),
});
