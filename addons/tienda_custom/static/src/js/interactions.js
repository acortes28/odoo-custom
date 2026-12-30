/** @odoo-module **/

import publicWidget from "@web/legacy/js/public/public_widget";

publicWidget.registry.TiendaTopbar = publicWidget.Widget.extend({
    selector: ".tc-topbar",

    start() {
        const messages = this.el.querySelectorAll(".tc-topbar-msg");
        const reduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
        let current = 0;
        if (!reduced) {
            this.timer = setInterval(() => {
                messages[current].classList.remove("is-active");
                current = (current + 1) % messages.length;
                messages[current].classList.add("is-active");
            }, 4000);
        }
        return this._super(...arguments);
    },

    destroy() {
        clearInterval(this.timer);
        this._super(...arguments);
    },
});

publicWidget.registry.TiendaTabs = publicWidget.Widget.extend({
    selector: ".tc-tabs",
    events: { "click .tc-tab": "_onClick" },

    _onClick(ev) {
        for (const tab of this.el.querySelectorAll(".tc-tab")) {
            const active = tab === ev.currentTarget;
            tab.classList.toggle("is-active", active);
            tab.setAttribute("aria-expanded", active);
            tab.nextElementSibling.classList.toggle("is-active", active);
        }
    },
});
