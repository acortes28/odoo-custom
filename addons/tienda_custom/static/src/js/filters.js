/** @odoo-module **/

import publicWidget from "@web/legacy/js/public/public_widget";

publicWidget.registry.TiendaPrice = publicWidget.Widget.extend({
    selector: ".tc-price",
    events: {
        "input input[type=range]": "_onInput",
        "change input[type=range]": "_onChange",
    },

    start() {
        this.low = this.el.querySelector(".tc-min");
        this.high = this.el.querySelector(".tc-max");
        this._paint();
        return this._super(...arguments);
    },

    _onInput(ev) {
        // Ningún tirador puede pasar al otro
        if (Number(this.low.value) > Number(this.high.value)) {
            ev.currentTarget.value = (ev.currentTarget === this.low ? this.high : this.low).value;
        }
        this._paint();
    },

    // El precio se aplica con "Filtrar": se evita el envío automático de Odoo
    _onChange(ev) {
        ev.stopPropagation();
    },

    // Refleja la posición de los tiradores; también al iniciar, por si se movieron antes de cargar
    _paint() {
        const min = this.el.querySelector(".tc-min-value");
        const max = this.el.querySelector(".tc-max-value");
        min.value = this.low.value;
        max.value = this.high.value;
        min.disabled = this.low.value === this.low.min;
        max.disabled = this.high.value === this.high.max;

        const slider = this.el.querySelector(".tc-slider");
        const floor = Number(this.low.min);
        const span = Number(this.low.max) - floor || 1;
        slider.style.setProperty("--tc-from", (Number(this.low.value) - floor) / span);
        slider.style.setProperty("--tc-to", (Number(this.high.value) - floor) / span);

        const format = new Intl.NumberFormat("es-CL");
        for (const [input, selector] of [[this.low, ".tc-min-label"], [this.high, ".tc-max-label"]]) {
            this.el.querySelector(selector).textContent =
                this.el.dataset.symbol + format.format(Number(input.value));
        }
    },
});
