import { _t } from "@web/core/l10n/translation";
import { patch } from "@web/core/utils/patch";
import { PrepDisplay } from "@pos_enterprise/app/components/preparation_display/preparation_display";

patch(PrepDisplay.prototype, {
    /** The time filter: the native template keeps its labels as string literals. */
    get timeFilters() {
        return [
            ["now", _t("Now")],
            ["today", _t("Today")],
            ["tomorrow", _t("Tomorrow")],
            ["next_days", _t("Next days")],
        ];
    },
});
