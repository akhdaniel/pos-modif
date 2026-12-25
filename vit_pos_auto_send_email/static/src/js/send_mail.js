import { onMounted } from "@odoo/owl";
import { patch } from "@web/core/utils/patch";
import { ReceiptScreen } from "@point_of_sale/app/screens/receipt_screen/receipt_screen";

patch(ReceiptScreen.prototype, {
    setup() {
        super.setup(...arguments);
        onMounted(() => this.autoSendReceipt());
    },
    autoSendReceipt() {
        const order = this.currentOrder;
        // Reloading the page must not send the receipt twice.
        if (!this.pos.config.send_auto_email || order.uiState.receiptEmailSent) {
            return;
        }
        // Without a connection the order is not on the server yet: the
        // cashier can still press the standard send button later.
        if (this.isValidEmail && order.isSynced) {
            order.uiState.receiptEmailSent = true;
            this.actionSendReceiptOnEmail();
        }
    },
});
