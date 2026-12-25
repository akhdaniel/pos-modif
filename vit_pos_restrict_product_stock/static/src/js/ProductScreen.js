import { patch } from "@web/core/utils/patch";
import { ProductScreen } from "@point_of_sale/app/screens/product_screen/product_screen";

// First warning: when the cashier taps a product card.
patch(ProductScreen.prototype, {
    async addProductToOrder(product) {
        if (this.pos.isOutOfStock(product) && !(await this.pos.confirmOutOfStock([product]))) {
            return;
        }
        return super.addProductToOrder(...arguments);
    },
});
