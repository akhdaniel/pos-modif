import { patch } from "@web/core/utils/patch";
import { ProductCard } from "@point_of_sale/app/components/product_card/product_card";

patch(ProductCard.prototype, {
    get stockBadges() {
        const config = this.env.services.pos.config;
        const { product } = this.props;
        const template = product.product_tmpl_id || product;
        if (!config.is_display_stock || !template.is_storable) {
            return [];
        }
        const badges = [];
        if (config.stock_type !== "virtual_qty") {
            badges.push({ class: "display_qty", qty: product.qty_available });
        }
        if (config.stock_type !== "qty_on_hand") {
            badges.push({ class: "display_virtual", qty: product.virtual_available });
        }
        return badges;
    },
});
