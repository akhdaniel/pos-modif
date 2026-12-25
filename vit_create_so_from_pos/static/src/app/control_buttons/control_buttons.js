import { _t } from "@web/core/l10n/translation";
import { patch } from "@web/core/utils/patch";
import { AlertDialog } from "@web/core/confirmation_dialog/confirmation_dialog";
import { ControlButtons } from "@point_of_sale/app/screens/product_screen/control_buttons/control_buttons";
import { ask } from "@point_of_sale/app/utils/make_awaitable_dialog";

patch(ControlButtons.prototype, {
    async clickCreateSaleOrder() {
        const { pos, dialog } = this;
        const order = pos.getOrder();
        const partner = order.getPartner();
        if (!partner) {
            dialog.add(AlertDialog, {
                title: _t("Missing Customer"),
                body: _t("Please select a customer first."),
            });
            return;
        }
        if (order.isEmpty()) {
            dialog.add(AlertDialog, {
                title: _t("Empty Cart"),
                body: _t("Please add at least one product."),
            });
            return;
        }
        const details = {
            partner_id: partner.id,
            pricelist_id: order.pricelist_id?.id,
            lines: order.getOrderlines().map((line) => ({
                product_id: line.product_id.id,
                quantity: line.qty,
                price_unit: line.price_unit,
                discount: line.getDiscount(),
            })),
        };
        const result = await pos.data.call("sale.order", "create_saleorder_from_pos", [details]);

        // The cart is now a quotation: empty it for the next customer.
        [...order.lines].forEach((line) => order.removeOrderline(line));
        order.setPartner(false);

        const confirmed = await ask(dialog, {
            title: _t("Sales Order Created"),
            body: _t("Sales Order %s has been created. Confirm it now?", result.name),
            confirmLabel: _t("Confirm Order"),
            cancelLabel: _t("Keep as Quotation"),
        });
        if (confirmed) {
            await pos.data.call("sale.order", "action_confirm", [[result.id]]);
        }
    },
});
