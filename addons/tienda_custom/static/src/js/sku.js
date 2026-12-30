/** @odoo-module **/

import publicWidget from "@web/legacy/js/public/public_widget";

publicWidget.registry.TiendaSku = publicWidget.Widget.extend({
    selector: ".tc-sku",
    events: { click: "_onClick" },

    async _onClick() {
        const code = this.el.querySelector(".tc-sku-code");
        await navigator.clipboard.writeText(this.el.dataset.sku);
        code.textContent = "Copiado";
        setTimeout(() => {
            code.textContent = this.el.dataset.sku;
        }, 1500);
    },
});
