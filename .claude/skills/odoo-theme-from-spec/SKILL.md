---
name: "odoo-theme-from-spec"
description: "Convierte una especificación ui-spec/ en un módulo de Odoo que replica el diseño en website_sale con QWeb, SCSS y JS. Usar al implementar en Odoo el look and feel de otra tienda."
---

# Implementar una ui-spec en Odoo eCommerce

Entrada: la carpeta `ui-spec/`. Si no existe o falta el componente pedido, decirlo y no inventar valores.

## Antes de escribir

1. Confirmar la versión de Odoo. Los nombres de plantillas, assets y APIs de JavaScript cambian entre versiones.
2. Leer en el código de esa versión la plantilla que se va a heredar. No escribir un XPath de memoria. En el contenedor, ubicar el módulo con:
   `docker compose exec odoo python3 -c "import odoo.addons.website_sale as m; print(m.__path__)"`
3. Hacer `ui-spec/mapping.md` con una fila por componente: componente de Magento, plantilla de Odoo, y una de estas vías:
   - Configuración nativa
   - Solo SCSS
   - Herencia QWeb
   - JavaScript
   - Desarrollo de backend
   - Sin equivalente: requiere decisión del cliente

Mostrar el mapeo antes de implementar. Los "sin equivalente" son decisiones de alcance.

## Orden de trabajo

1. Tokens: colores, tipografía, radios y espaciado.
2. Header, menú y footer.
3. Tarjeta de producto y catálogo.
4. Ficha de producto.
5. Carrito.
6. Checkout y cuenta, al final y con cambios mínimos de estructura.

Terminar y comparar una pieza antes de seguir con la próxima.

## Reglas de implementación

- Un módulo propio con `depends` en `website_sale`. Nunca modificar el código de Odoo.
- Preferir en este orden: variables, SCSS, herencia QWeb y JavaScript.
- Definir los tokens una sola vez en SCSS y usarlos en todo el módulo.
- En Odoo 18, las variables de tema se cargan en `web._assets_primary_variables` y los estilos y JS públicos en `web.assets_frontend`.
- XPath por `id` o clase estable, no por posición. Evitar `position="replace"`: otros módulos heredan los mismos nodos.
- Conservar los `id`, clases, `name` y campos ocultos que usa el JavaScript de Odoo, sobre todo en variantes, carrito y pago.
- No copiar el HTML, CSS ni JavaScript de Magento. Reproducir el resultado sobre la estructura de Odoo.
- Prefijo propio en las clases, por ejemplo `tc-`.
- En Odoo 18, interacción simple con `publicWidget`. Verificar el mecanismo en otras versiones.
- Textos traducibles, foco visible y uso con teclado.
- No editar con el editor visual las páginas personalizadas por código: puede crear una copia de la vista con prioridad sobre el XML.

## Al terminar cada pieza

1. Actualizar el módulo con `-u` y revisar que no haya `ERROR` ni `CRITICAL` en el log.
2. Revisar la consola del navegador.
3. Probar que agregar al carrito, cambiar variante y pagar con el proveedor Demo sigan funcionando.
4. Pasar la skill `visual-parity-check`, si está disponible.

Informar qué quedó igual, qué difiere y por qué.