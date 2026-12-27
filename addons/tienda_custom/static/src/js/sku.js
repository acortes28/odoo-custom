/** @odoo-module **/

import publicWidget from "@web/legacy/js/public/public_widget";

publicWidget.registry.TiendaSku = publicWidget.Widget.extend({
    selector: ".tc-sku",
    events: { click: "_onClick" },

    async _onClick() {
        const sku = this.el.dataset.sku;
        await navigator.clipboard.writeText(sku);
        this.el.textContent = "SKU copiado";
        setTimeout(() => {
            this.el.textContent = `SKU: ${sku}`;
        }, 1500);
    },
});