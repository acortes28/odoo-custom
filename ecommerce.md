# Resumen: eCommerce de Odoo 18 en local

**Fecha:** 26 de diciembre de 2026
**Proyecto:** `odoo-custom`
**Objetivo:** Implementar el eCommerce nativo de Odoo y personalizar su frontend con código, sin usar el editor visual.

## 1. Entorno

| Componente | Detalle |
|---|---|
| Equipo | macOS (Apple Silicon) |
| Contenedores | Docker Compose, servicios `odoo` y `db` |
| ERP | Odoo 18.0 (imagen `odoo:18.0`, Community) |
| Base de datos | PostgreSQL 17 |
| Base de la tienda | `odoo_shop` |
| Módulos propios | `addons/`, montado en `/mnt/extra-addons` |
| Tienda | http://localhost:8069/shop |

## 2. Cómo funciona el eCommerce de Odoo

La tienda es el módulo `website_sale`. Comparte base de datos con ventas e inventario, por lo que se instala, se configura y se extiende.

**Producto publicado → carrito → pago → pedido confirmado → picking → despacho**

| Pieza | Módulo | Modelo principal |
|---|---|---|
| Sitio web | `website` | `website` |
| Tienda y carrito | `website_sale` | `product.template`, `sale.order` |
| Stock en la tienda | `website_sale_stock` | `stock.quant` |
| Picking y despacho | `stock` | `stock.picking` |
| Lotes y series | `stock` | `stock.lot` |
| Pagos | `payment` | `payment.provider`, `payment.transaction` |
| Métodos de envío | `delivery` | `delivery.carrier` |

El carrito es un `sale.order` en borrador. Al pagarse, se confirma y genera el picking.

### Instalación de la tienda

```bash
docker compose stop odoo
docker compose run --rm odoo \
  -d odoo_shop \
  -i website_sale,website_sale_stock \
  --stop-after-init
docker compose up -d odoo
```

## 3. Personalización del frontend con código

**Enfoque elegido:** un módulo propio que hereda de `website_sale`, sin modificar el código de Odoo.

| Qué se cambia | Tecnología |
|---|---|
| HTML | QWeb (XML) con herencia y XPath |
| Estilos | SCSS sobre Bootstrap 5 |
| Interacción | JavaScript con `publicWidget`, u OWL para componentes complejos |
| Datos de la página | Controladores Python |

Un frontend separado (React o Next.js) también es posible, pero obliga a rehacer carrito, sesión, checkout y pagos, además de crear la API.

### Plantillas principales de `website_sale`

| Página | Plantillas |
|---|---|
| Catálogo | `products`, `products_item` |
| Ficha | `product` |
| Carrito | `cart`, `cart_lines` |
| Checkout | `checkout_layout`, `payment`, `confirmation` |

## 4. Módulo `tienda_custom`

**Qué hace:**

- Muestra el SKU bajo el nombre del producto.
- Copia el SKU al hacer clic.
- Aplica bordes redondeados y sombra a las tarjetas del catálogo.

### Estructura

```text
addons/tienda_custom/
├── __init__.py              (vacío)
├── __manifest__.py
├── views/
│   └── templates.xml
└── static/src/
    ├── scss/tienda.scss
    └── js/sku.js
```

### `__manifest__.py`

```python
{
    "name": "Tienda Custom",
    "version": "18.0.1.0.0",
    "depends": ["website_sale"],
    "data": ["views/templates.xml"],
    "assets": {
        "web.assets_frontend": [
            "tienda_custom/static/src/scss/tienda.scss",
            "tienda_custom/static/src/js/sku.js",
        ],
    },
    "license": "LGPL-3",
}
```

### `views/templates.xml`

```xml
<?xml version="1.0" encoding="utf-8"?>
<odoo>

    <template id="product_sku" inherit_id="website_sale.product">
        <xpath expr="//div[@id='product_details']/h1" position="after">
            <button t-if="product.default_code"
                    type="button"
                    class="tc-sku btn btn-sm btn-light mb-2"
                    t-att-data-sku="product.default_code">
                SKU: <t t-out="product.default_code"/>
            </button>
        </xpath>
    </template>

    <template id="product_card" inherit_id="website_sale.products_item">
        <xpath expr="//form[hasclass('oe_product_cart')]" position="attributes">
            <attribute name="class" add="tc-card" separator=" "/>
        </xpath>
    </template>

</odoo>
```

### `static/src/scss/tienda.scss`

```scss
.tc-card {
    border-radius: 12px;
    overflow: hidden;
    transition: box-shadow .2s;

    &:hover {
        box-shadow: 0 8px 24px rgba(0, 0, 0, .12);
    }
}

.tc-sku {
    font-family: monospace;
}
```

### `static/src/js/sku.js`

```javascript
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
```

### Conceptos aplicados

| Concepto | Para qué sirve |
|---|---|
| `depends` | Carga `website_sale` antes que el módulo |
| `web.assets_frontend` | Paquete de CSS y JS del sitio público |
| `inherit_id` | Indica la plantilla que se modifica, sin copiarla |
| `xpath` | Ubica el punto exacto del cambio |
| `position` | `before`, `after`, `inside`, `replace` o `attributes` |
| `t-if`, `t-out`, `t-att-*` | Condición, impresión segura y atributos dinámicos |
| `selector`, `events` | Conectan el widget con el DOM y sus eventos |

## 5. Flujo de trabajo

```bash
# Instalar el módulo por primera vez
docker compose stop odoo
docker compose run --rm odoo -d odoo_shop -i tienda_custom --stop-after-init
docker compose up -d odoo

# Aplicar cambios posteriores
docker compose stop odoo
docker compose run --rm odoo -d odoo_shop -u tienda_custom --stop-after-init
docker compose up -d odoo
```

- Para depurar SCSS y JS: `http://localhost:8069/shop?debug=assets`.
- No editar con el editor visual las páginas que se personalizan por código: Odoo puede crear una copia de la vista que tiene prioridad sobre el XML.
- El portapapeles funciona en `localhost`; en producción exige HTTPS.

## 6. Estado actual

| Actividad | Estado |
|---|---|
| Base `odoo_shop` con la tienda funcionando | Realizada |
| Producto de prueba con referencia `SKU-001` | Realizada |
| Módulo `tienda_custom` instalado | Realizada |
| SKU visible en la ficha | Realizada |
| Lotes, series y carga de stock | Pendiente |
| Proveedor de pago Demo | Pendiente |
| Compra completa hasta el despacho | Pendiente |
| Rediseño de catálogo, ficha y checkout | Pendiente |

## 7. Próximos pasos

1. Activar lotes y series, y cargar stock.
2. Configurar el proveedor de pago Demo.
3. Hacer una compra completa y validar el despacho con su lote o serie.
4. Rediseñar el catálogo, luego la ficha y al final el checkout.
5. Versionar `tienda_custom` con Git.

## 8. Por validar para un proyecto en Chile

- **Boletas y facturas electrónicas (SII):** las cubre `l10n_cl_edi`. Confirmar que requiere Enterprise.
- **Webpay:** confirmar el módulo de terceros o el desarrollo necesario. Mercado Pago viene incluido.
- **Couriers chilenos:** evaluar conectores de terceros o desarrollo propio.
- **Picking con lector de código de barras:** confirmar que la app Barcode requiere Enterprise.

## 9. Referencias

- [Pedido y checkout, Odoo 18](https://www.odoo.com/documentation/18.0/applications/websites/ecommerce/checkout.html)
- [Proveedores de pago, Odoo 18](https://www.odoo.com/documentation/18.0/applications/finance/payment_providers.html)
- [Localización chilena, Odoo 18](https://www.odoo.com/documentation/18.0/applications/finance/fiscal_localizations/chile.html)
- [Código fuente de Odoo 18](https://github.com/odoo/odoo/tree/18.0/addons/website_sale)