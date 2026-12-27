import { _t } from "@web/core/l10n/translation";
import { patch } from "@web/core/utils/patch";
import { FloorScreen } from "@pos_restaurant/app/floor_screen/floor_screen";

patch(FloorScreen.prototype, {
    /**
     * The native method of 18.0 titles its confirmation `Removing floor ${name}`,
     * without _t(). Only that title is replaced, by the translated one of 19.0;
     * the rest of the method is the native one.
     */
    async deleteFloor() {
        const dialog = this.dialog;
        const floorName = this.activeFloor.name;
        const englishTitle = `Removing floor ${floorName}`;
        this.dialog = Object.create(dialog, {
            add: {
                value: (component, props, ...rest) =>
                    dialog.add(
                        component,
                        props?.title === englishTitle
                            ? { ...props, title: _t("Removing floor %s", floorName) }
                            : props,
                        ...rest
                    ),
            },
        });
        try {
            return await super.deleteFloor(...arguments);
        } finally {
            this.dialog = dialog;
        }
    },
});
