import { _t } from "@web/core/l10n/translation";
import { patch } from "@web/core/utils/patch";
import { SelectionPopup } from "@point_of_sale/app/components/popups/selection_popup/selection_popup";
import { ask, makeAwaitable } from "@point_of_sale/app/utils/make_awaitable_dialog";
import { PosStore } from "@point_of_sale/app/services/pos_store";

patch(PosStore.prototype, {
    async onClickSaleOrder(clickedOrderId) {
        if (!this.config.create_so) {
            return super.onClickSaleOrder(...arguments);
        }
        const saleOrder = await this._getSaleOrder(clickedOrderId);
        const list = [];
        if (["draft", "sent"].includes(saleOrder.state)) {
            list.push({ id: "0", label: _t("Confirm Order"), item: "confirm" });
        }
        list.push({ id: "1", label: _t("Cancel Order"), item: "cancel" });
        list.push({ id: "2", label: _t("More Options"), item: "more" });

        const action = await makeAwaitable(this.dialog, SelectionPopup, {
            title: _t("What do you want to do?"),
            list,
        });
        if (action === "confirm") {
            await this.data.call("sale.order", "action_confirm", [[clickedOrderId]]);
        } else if (action === "cancel") {
            const sure = await ask(this.dialog, {
                title: _t("Cancel Sales Order"),
                body: _t("Are you sure you want to cancel %s?", saleOrder.name),
                confirmLabel: _t("Cancel Order"),
                cancelLabel: _t("Discard"),
            });
            if (sure) {
                await this.data.call("sale.order", "action_cancel", [[clickedOrderId]]);
            }
        } else if (action === "more") {
            // Standard Odoo: settle the order or apply a down payment
            return super.onClickSaleOrder(...arguments);
        }
    },
});
