---
name: "visual-parity-check"
description: "Compara una tienda Odoo con el diseño original (medidas, capturas y comportamiento) y reporta las diferencias por gravedad, sin corregirlas. Usar después de implementar una pieza de una ui-spec o al pedir revisar la paridad visual."
---

# Comprobar la paridad visual

Compara, no corrige. Quien revisa parte de las mediciones, no de lo que dice haber hecho quien implementó.

## Condiciones iguales

Sin esto, las diferencias no significan nada:
- Mismo ancho, alto, zoom, idioma y escala de píxeles.
- El mismo producto o uno con igual largo de nombre, precio, descuento e imágenes.
- Mismo estado de sesión y de carrito.
- Fuentes e imágenes cargadas; carruseles y animaciones detenidos; cookies y popups cerrados.

Anotar cualquier condición que no se pueda igualar.

## Tres comparaciones

1. **Medidas.** Con `browser_evaluate`, obtener en ambos sitios `getComputedStyle` y `getBoundingClientRect` de los mismos componentes. Tolerancia inicial, ajustable con el cliente:
   - Color, fuente y peso: iguales.
   - Tamaño de texto: 1 px.
   - Espaciado y dimensiones: 4 px.
2. **Capturas.** A 390, 768 y 1440 de ancho, página completa y por componente. Mirar ambas imágenes. Si hay una herramienta de diferencia de píxeles, usarla por componente: en páginas completas, un pequeño desplazamiento marca como distinto todo lo que queda debajo.
3. **Comportamiento.** Recorrer `ui-spec/flows.md` en la tienda nueva: menú, filtros, variantes, carrito, validaciones, hover, foco y teclado.

No confirmar compras en producción. En la tienda nueva, usar el proveedor de pago de prueba.

## Reporte

Guardar en `ui-spec/parity/<pagina>.md`:

| Componente | Ancho | Original | Nuevo | Gravedad | Causa probable |
|---|---|---|---|---|---|

Gravedad:
- **Bloqueante:** impide comprar o rompe la página.
- **Alta:** un cliente la nota a simple vista.
- **Baja:** solo se nota al comparar.
- **Aceptada:** diferencia aprobada por el cliente, con fecha y quién la aprobó.

Terminar con la cantidad por gravedad y lo que no se pudo comparar. No dar un porcentaje de similitud sin explicar cómo se calculó. No llamar "idéntica" a una página que tenga diferencias abiertas.