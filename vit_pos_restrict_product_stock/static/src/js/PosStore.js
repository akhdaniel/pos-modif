import { patch } from "@web/core/utils/patch";
import { _t } from "@web/core/l10n/translation";
import { PosStore } from "@point_of_sale/app/services/pos_store";
import { ask } from "@point_of_sale/app/utils/make_awaitable_dialog";

patch(PosStore.prototype, {
    // The POS keeps products in the browser cache, so read the latest stock
    // when it starts and again after every order that reaches the server.
    async afterProcessServerData() {
        await this.refreshStock(this.models["product.template"].getAll());
        return super.afterProcessServerData(...arguments);
    },
    async postSyncAllOrders(orders) {
        await super.postSyncAllOrders(...arguments);
        const products = orders.flatMap((order) =>
            order.lines.map((line) => line.product_id?.product_tmpl_id)
        );
        await this.refreshStock(products.filter(Boolean));
    },
    async refreshStock(products) {
        const { is_display_stock, is_restrict_product } = this.config;
        if ((!is_display_stock && !is_restrict_product) || !products.length) {
            return;
        }
        const ids = [...new Set(products.map((product) => product.id))];
        // silentCall returns false when offline: the last known stock stays.
        const stock = await this.data.silentCall("pos.config", "get_pos_stock", [
            [this.config.id],
            ids,
        ]);
        for (const [model, records] of Object.entries(stock || {})) {
            for (const { id, qty_available, virtual_available } of records) {
                this.models[model].get(id)?.update({ qty_available, virtual_available });
            }
        }
    },

    isOutOfStock(product) {
        // Services and untracked products have no stock to check.
        const template = product.product_tmpl_id || product;
        if (!this.config.is_restrict_product || !template.is_storable) {
            return false;
        }
        const noStock = product.qty_available <= 0;
        const noForecast = product.virtual_available <= 0;
        return {
            qty_on_hand: noStock,
            virtual_qty: noForecast,
            both: noStock && noForecast,
        }[this.config.stock_type];
    },
    confirmOutOfStock(products) {
        const names = [...new Set(products.map((product) => product.display_name))];
        return ask(this.dialog, {
            title: _t("Out of Stock"),
            body: _t("%s is out of stock. Do you want to proceed?", names.join(", ")),
            confirmLabel: _t("Order"),
            cancelLabel: _t("Cancel"),
        });
    },
    async checkCartStock() {
        const products = this.getOrder()
            .lines.filter((line) => line.qty > 0)
            .map((line) => line.product_id)
            .filter((product) => this.isOutOfStock(product));
        return !products.length || (await this.confirmOutOfStock(products));
    },

    // Second warning: when the cashier goes to the payment.
    async pay() {
        if (await this.checkCartStock()) {
            return super.pay(...arguments);
        }
    },
    async validateOrderFast() {
        if (await this.checkCartStock()) {
            return super.validateOrderFast(...arguments);
        }
    },
});
