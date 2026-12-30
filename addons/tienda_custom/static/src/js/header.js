/** @odoo-module **/

import publicWidget from "@web/legacy/js/public/public_widget";

publicWidget.registry.TiendaSearch = publicWidget.Widget.extend({
    selector: "header#top",
    events: {
        "click .tc-search-open": "_onOpen",
        "click .tc-search-close": "_onClose",
    },

    _onOpen() {
        this.el.querySelector(".tc-search").showModal();
    },

    _onClose() {
        this.el.querySelector(".tc-search").close();
    },
});
