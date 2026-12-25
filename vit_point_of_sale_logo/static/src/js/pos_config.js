import { patch } from "@web/core/utils/patch";
import { imageUrl } from "@web/core/utils/urls";
import { getImageDataUrl } from "@point_of_sale/utils";
import { PosConfig } from "@point_of_sale/app/models/pos_config";

patch(PosConfig.prototype, {
    // Called once when the POS starts: keep the logo in memory so the
    // receipt can still be printed when the connection drops.
    async cacheReceiptLogo() {
        await super.cacheReceiptLogo();
        if (this.image) {
            try {
                this.uiState.posLogoDataUrl = await getImageDataUrl(this.getPosLogoUrl());
            } catch {
                console.warn("POS logo could not be cached");
            }
        }
    },
    getPosLogoUrl() {
        return (
            this.uiState.posLogoDataUrl ||
            imageUrl("pos.config", this.id, "image", {
                width: 256,
                height: 256,
                unique: this.write_date,
            })
        );
    },
    // Used by the standard ReceiptHeader template.
    get receiptLogoUrl() {
        if (this.logo_option === "pos" && this.image) {
            return this.getPosLogoUrl();
        }
        return super.receiptLogoUrl;
    },
});
