import { registry } from "@web/core/registry";

function searchMenu(section, item) {
    return [
        {
            content: "open the search menu",
            trigger: ".o_control_panel .o_searchview_dropdown_toggler",
            run: "click",
        },
        {
            content: `choose ${item}`,
            trigger: `${section} .o_menu_item:contains("${item}")`,
            run: "click",
        },
        {
            content: "close the search menu",
            trigger: ".o_control_panel .o_searchview_dropdown_toggler",
            run: "click",
        },
    ];
}

const MODULE = "olb_pos_preparation_display_kitchen_analysis";

function kitchenList(action, title) {
    return [
        {
            content: `open ${title}`,
            trigger: ".o_action_manager",
            run() {
                window.location.href = `/odoo/action-${MODULE}.${action}`;
            },
            expectUnloadPage: true,
        },
        {
            content: `${title} is shown`,
            trigger: `.o_breadcrumb:contains("${title}")`,
        },
    ];
}

registry.category("web_tour.tours").add("pos_kitchen_analysis_tour", {
    url: `/odoo/action-${MODULE}.action_pos_pdis_kitchen_orders`,
    steps: () => [
        {
            content: "Kitchen Orders is shown",
            trigger: '.o_breadcrumb:contains("Kitchen Orders")',
        },
        {
            content: "the kitchen orders show the employee",
            trigger: '.o_list_view .o_data_row td[name="employee_id"]:contains("Ana Cashier")',
        },
        ...searchMenu(".o_group_by_menu", "Employee"),
        {
            content: "one group per employee",
            trigger: '.o_group_name:contains("Luis Waiter (1)")',
        },
        {
            trigger: '.o_group_name:contains("Ana Cashier (2)")',
        },
        ...kitchenList("action_pos_pdis_kitchen_orderlines", "Order Lines"),
        ...searchMenu(".o_filter_menu", "Pending"),
        {
            content: "the delivered drink is no longer pending",
            trigger: '.o_list_view:not(:has(td[name="product_id"]:contains("Lemonade"))) .o_data_row td[name="product_id"]:contains("Pizza")',
        },
        ...kitchenList("action_pos_pdis_kitchen_order_stages", "Line Stages"),
        ...searchMenu(".o_filter_menu", "Finished"),
        {
            content: "only the drink finished, on the bar",
            trigger: '.o_list_view:not(:has(td[name="prep_display_id"]:contains("Oven"))) .o_data_row td[name="prep_display_id"]:contains("Bar")',
        },
        ...kitchenList("action_pos_pdis_kitchen_stage_history", "Stage History"),
        ...searchMenu(".o_group_by_menu", "Employee"),
        {
            content: "the stage history keeps the employee of each order",
            trigger: '.o_group_name:contains("Ana Cashier")',
        },
        ...kitchenList("action_pos_pdis_kitchen_stage_time", "Average Time per Stage"),
        {
            content: "the average time per stage opens as a pivot",
            trigger: ".o_pivot_view .o_pivot",
        },
        ...kitchenList("action_pos_pdis_kitchen_stages", "Preparation Stages"),
        {
            trigger: '.o_list_view .o_data_row td[name="name"]:contains("Delivered")',
        },
    ],
});
