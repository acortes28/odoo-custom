/** @odoo-module **/

import publicWidget from "@web/legacy/js/public/public_widget";

publicWidget.registry.TiendaProductRow = publicWidget.Widget.extend({
    selector: ".tc-row",
    events: { "click .tc-row-arrow": "_onClick" },

    _onClick(ev) {
        const track = this.el.querySelector(".tc-row-track");
        track.scrollBy({ left: Number(ev.currentTarget.dataset.dir) * track.clientWidth, behavior: "smooth" });
    },
});
