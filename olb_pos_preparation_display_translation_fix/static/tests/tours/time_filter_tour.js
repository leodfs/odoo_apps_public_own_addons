import { registry } from "@web/core/registry";

// Runs with a user in Peruvian Spanish.
registry.category("web_tour.tours").add("olb_pos_preparation_display_translation_fix.TimeFilterTour", {
    steps: () => [
        {
            content: "show the filters if they are hidden",
            trigger: "body:has(.o_pdis_sidebar)",
            run: () => {
                if (document.querySelector(".o_pdis_sidebar.d-none")) {
                    document.querySelector("button .oi.fa-fw").closest("button").click();
                }
            },
        },
        {
            content: "the time filter is in Spanish",
            trigger: ".o_pdis_time:contains('Ahora'):contains('Hoy'):contains('Mañana'):contains('Próximos días')",
        },
        {
            content: "nothing of the time filter is left in English",
            trigger: ".o_pdis_time",
            run: () => {
                const text = document.querySelector(".o_pdis_time").innerText;
                for (const english of ["Now", "Today", "Tomorrow", "Next days"]) {
                    if (text.includes(english)) {
                        throw new Error(`"${english}" is still in the time filter`);
                    }
                }
            },
        },
    ],
});
