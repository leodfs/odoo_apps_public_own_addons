import { registry } from "@web/core/registry";
import { stepUtils } from "@web_tour/tour_utils";
import tourUtils from "@sale/js/tours/tour_utils";

registry.category("web_tour.tours").add("olb_sale_search_category_display.SearchTour", {
    steps: () => [
        ...tourUtils.selectCustomer("PSC Tour Customer"),
        {
            content: "Add a line",
            trigger: 'a:contains("Add a product")',
            run: "click",
        },
        {
            content: "Search by brand and a word of the name, in any order",
            trigger: '.o_data_row div[name="product_template_id"] input',
            run: "edit mobil 20w50",
        },
        {
            content: "The product is listed with its reference and its brand as a tag",
            trigger:
                'ul.ui-autocomplete a:contains("Engine Oil 20W50"):has(.text-muted:contains("PSC-003")):has(.o_badge:contains("MOBIL"))',
        },
        {
            content: "The other brand is not proposed",
            trigger: 'ul.ui-autocomplete:not(:has(.o_badge:contains("CASTROL")))',
        },
        {
            content: "Pick it",
            trigger: 'ul.ui-autocomplete a:has(.o_badge:contains("MOBIL"))',
            run: "click",
        },
        {
            content: "The line keeps Odoo's product name, without the brand",
            trigger: '.o_data_row div[name="product_template_id"] input:value("Engine Oil 20W50")',
        },
        ...stepUtils.saveForm(),
    ],
});
