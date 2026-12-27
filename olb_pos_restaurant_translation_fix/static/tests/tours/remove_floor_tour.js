import * as Chrome from "@point_of_sale/../tests/tours/utils/chrome_util";
import * as Dialog from "@point_of_sale/../tests/tours/utils/dialog_util";
import { negate } from "@point_of_sale/../tests/tours/utils/common";
import { registry } from "@web/core/registry";

// Runs with a manager in Peruvian Spanish.
registry.category("web_tour.tours").add("olb_pos_restaurant_translation_fix.RemoveFloorTour", {
    steps: () =>
        [
            Chrome.startPoS(),
            Dialog.confirm(),
            {
                content: "the floor plan is shown",
                trigger: ".floor-screen",
            },
            Chrome.clickMenuButton(),
            {
                content: "edit the plan",
                trigger: "span.dropdown-item",
                run: () => {
                    [...document.querySelectorAll("span.dropdown-item")]
                        .find((el) => /^Editar/.test(el.innerText.trim()))
                        .click();
                },
            },
            {
                content: "remove the floor",
                trigger: ".edit-buttons i.fa-trash",
                run: "click",
            },
            {
                content: "the confirmation names the floor in Spanish",
                trigger: ".modal .modal-header:contains('Eliminar el piso Main Floor')",
            },
            {
                content: "nothing of the title is left in English",
                trigger: negate(".modal .modal-header:contains('Removing floor')"),
            },
            {
                content: "keep the floor",
                trigger: ".modal .modal-footer .btn-secondary",
                run: "click",
            },
            {
                content: "the floor is still there",
                trigger: ".floor-screen",
            },
        ].flat(),
});
