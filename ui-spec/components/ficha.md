# 8. Ficha de producto
SEVEN J JACKET. Relevado el 2026-12-27. Medidas en px CSS. Capturas en `../screens/`.

## Disposición
| | 1440 | 390 |
|---|---|---|
| Estructura | 2 columnas de 570: galería (x=135) e información (x=735) | 1 columna de 360: galería y luego información |
| Galería | 570x500 | 360x280 |
| Imagen principal | 475x500 | 265x280, con flechas circulares |
| Miniaturas | 70x70 verticales a la izquierda, paso 80, flechas arriba y abajo | igual, menos visibles |

Imagen: zoom al pasar el mouse (archivo de 1200 px). La miniatura pulsada cambia la principal. El círculo -23% y la etiqueta "Nuevo Color" van sobre la imagen y **se superponen** (el círculo tapa parte del texto). Gesto de deslizar: no observado.

## Información (de arriba abajo)
| Elemento | Estilo |
|---|---|
| Título | 20px/600, tracking 0,5, `#222` |
| Precios | 25px/400; anterior `#878787` tachado a la izquierda, actual `#1c1c1c` |
| Descripción corta | 18px/400, lh 25,7 |
| Rótulos "TALLA:" y "COLOR:" | 14px/600 mayúsculas; el valor elegido al lado en 16px/400 |
| Talla | alto 35, padding lateral 20 (S 49, M 52), borde 1px `#ccc`, 12px/600 |
| Color | miniatura 40x60, borde `#ccc`, insignia "%" |
| Cantidad | caja 117x40, borde 1px `#222`, "−  1  +", número 16px/600 |
| Agregar al carro | 191x40, `#da2128`, 13px/600 blanco mayúsculas, padding lateral 34, sin radio |
| Guía de tallas | 16px/600 `#8e8e8e`. Enlace a `/guia-de-tallas` en la misma pestaña (no es modal; página no relevada) |
| Código | "No.:" 16px `#222` + número `#da2128` |

## Estados
| Elemento | Estado | Resultado |
|---|---|---|
| Talla | hover y seleccionada | halo `0 0 0 3px rgba(0,0,0,.15)`; texto `#333` en hover |
| Botón | hover | fondo y borde `#222` |
| Botón | foco (teclado) | sin cambio visible |
| Cantidad | "+" y "−" | 1 → 2 → 1; no baja de 1 |
| Talla/color agotado, botón deshabilitado o cargando, error de validación | | no observado |

## Al elegir talla M y color "561"
- Aparece "TALLA: M" y "COLOR: 561", con halo en ambas opciones.
- La imagen principal y **las 8 miniaturas** cambian a las del color.
- No cambian precio, descuento, código ni URL.
- La talla L no aparece (la ficha solo lista S, M y XL).

"Agregar al carro" no se pulsó.
Capturas: `ficha-1440.png`, `galeria-*.png`, `info-*.png`, `boton-hover-1440.png`, `producto-*.png`.
