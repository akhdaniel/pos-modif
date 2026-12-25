import { patch } from "@web/core/utils/patch";
import { PosStore } from "@point_of_sale/app/services/pos_store";
import { PosOrder } from "@point_of_sale/app/models/pos_order";
import { PosOrderline } from "@point_of_sale/app/models/pos_order_line";

const { DateTime } = luxon;

patch(PosOrder.prototype, {
    isPartnerBirthday() {
        const birthdate = this.partner_id?.birthdate;
        const today = DateTime.now();
        return Boolean(
            this.config.birthday_discount &&
                birthdate &&
                birthdate.day === today.day &&
                birthdate.month === today.month
        );
    },
    // Replace the previous birthday discount and leave manual discounts alone.
    setBirthdayRate(rate) {
        const oldRate = this.uiState.birthdayRate || 0;
        this.uiState.birthdayRate = rate;
        for (const line of this.lines) {
            if (line.getDiscount() === oldRate && !line.refunded_orderline_id) {
                line.setDiscount(rate);
            }
        }
    },
});

patch(PosOrderline.prototype, {
    hasBirthdayDiscount() {
        const rate = this.order_id?.uiState.birthdayRate;
        return Boolean(rate) && this.getDiscount() === rate;
    },
});

patch(PosStore.prototype, {
    // Runs when the cashier chooses or removes the customer.
    setPartnerToCurrentOrder(partner) {
        super.setPartnerToCurrentOrder(...arguments);
        this.applyBirthdayDiscount(this.getOrder());
    },
    async applyBirthdayDiscount(order) {
        const partner = order.getPartner();
        let allowed = order.isPartnerBirthday();
        if (allowed) {
            // The server knows about the orders of the other cashiers.
            allowed = await this.data.silentCall("pos.config", "check_pos_order", [
                [this.config.id],
                partner.id,
            ]);
        }
        if (order.getPartner() === partner) {
            order.setBirthdayRate(allowed ? Math.round(this.config.discount * 100) : 0);
        }
    },
    // Products added after the customer get the discount right away.
    async addLineToOrder(vals, order, ...args) {
        const rate = order.uiState.birthdayRate;
        if (rate && vals.discount === undefined && !vals.refunded_orderline_id) {
            vals = { ...vals, discount: rate };
        }
        return super.addLineToOrder(vals, order, ...args);
    },
});
