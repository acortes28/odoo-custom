# 5. Orden, cantidad por página y paginación
Categoría. Relevado el 2026-12-27. Medidas en px CSS. Capturas en `../screens/`.

## Barra superior de la grilla
| | 1440 | 390 |
|---|---|---|
| Cantidad | píldora 174x42: 12 / 16 / **20** por página | oculta |
| Orden | píldora 169x42: Nombre / Precio / **Posición** | 152x42 (texto cortado: "Ordenar por Posic") |
| Dirección | botón 57x40 con flecha | igual |

Píldoras: borde 1px `#ddd`, radio 40, texto 13px `#878787`. A la derecha a 1440; a 390 comparten fila con el ícono de filtros.
Foco: sin contorno visible. Hover: no observado.

## Paginación (al pie de la grilla)
- Centrada, borde superior 1px `#ddd`, padding superior 13, alto 52.
- "1 2 3 4 5 Siguiente", 14px/400, lh 38. Actual `#ec0101`, resto `#5b5b5b`; hover `#ec0101`.
- 107 productos. Página 2, "Anterior" y deshabilitados: no observado.

Capturas: `orden-1440.png`, `paginacion-*.png`.
