/* global posmodel */

import * as Chrome from "@point_of_sale/../tests/pos/tours/utils/chrome_util";
import * as Dialog from "@point_of_sale/../tests/generic_helpers/dialog_util";
import * as FloorScreen from "@pos_restaurant/../tests/tours/utils/floor_screen_util";
import * as ProductScreen from "@point_of_sale/../tests/pos/tours/utils/product_screen_util";
import { negate } from "@point_of_sale/../tests/generic_helpers/utils";
import { generatePreparationReceipts } from "@point_of_sale/../tests/pos/tours/utils/preparation_receipt_util";
import { registry } from "@web/core/registry";

// Runs with a waiter in Peruvian Spanish.
registry.category("web_tour.tours").add("olb_pos_restaurant_translation_fix.SpanishRestaurantTour", {
    steps: () =>
        [
            Chrome.startPoS(),
            Dialog.confirm(),
            FloorScreen.clickTable("5"),
            ProductScreen.clickDisplayedProduct("Coca-Cola"),
            ProductScreen.clickDisplayedProduct("Water"),
            {
                content: "the kitchen ticket labels the guests in Spanish",
                trigger: "body",
                run: async () => {
                    posmodel.getOrder().setCustomerCount(2);
                    const [ticket] = await generatePreparationReceipts();
                    const guests = ticket.querySelector(".pos-customer-info")?.textContent.replace(/\s+/g, " ").trim();
                    if (guests !== "Comensales: 2") {
                        throw new Error(`The kitchen ticket says "${guests}"`);
                    }
                },
            },
            {
                content: "open the bill splitting",
                trigger: "body",
                run: () => {
                    posmodel.navigate("SplitBillScreen", { orderUuid: posmodel.getOrder().uuid });
                },
            },
            {
                content: "the back button of the bill splitting is in Spanish",
                trigger: ".splitbill-screen .back-button:contains('Regresar')",
            },
            {
                content: "nothing of the button is left in English",
                trigger: negate(".splitbill-screen .back-button:contains('Back')"),
            },
            {
                content: "go back to the order",
                trigger: ".splitbill-screen .back-button",
                run: "click",
            },
            ProductScreen.isShown(),
        ].flat(),
});
