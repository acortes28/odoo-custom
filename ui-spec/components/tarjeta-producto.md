# 7. Tarjeta de producto

Página: `/hombre/vestuario-hombre.html`. Relevado el 2026-12-27.
Ejemplos: **HH BOX HOODIE** (sin descuento, "New Arrivals") y **SEVEN J JACKET** (-23%, "Nuevo Color").
Las tablas son de 1440; las diferencias a 390 están al final.

Medidas en px CSS (`getBoundingClientRect` / `getComputedStyle`). Posiciones `x,y` relativas a la tarjeta.

![Sin descuento](../screens/tarjeta-1440-sin-descuento-normal.png) ![Con descuento](../screens/tarjeta-1440-con-descuento-normal.png)

## Caja
- Tarjeta (`li.product-item`): 225 de ancho, padding lateral 15, contenido 195, margen inferior 30. Sin borde ni sombra.
- Alto: 484,4 (sin tecnología) / 486,3 (con tecnología).
- 4 por fila a 1440, sin separación entre cajas (30 visibles por el padding). Área de grilla: 870.

## Imagen
- `a.product-item-photo`: 195x260 (3:4). Archivo servido: 600x800.
- La foto visible es cuadrada (~195x195): el archivo 3:4 trae franjas blancas arriba y abajo, y el gris claro es parte de la fotografía (a la vista).
- Bajo la imagen, borde superior del bloque de datos: 2px `#e5e5e5`; padding superior 11.

## Etiquetas "New Arrivals" y "Nuevo Color"
Son **imágenes PNG** (248x55), no texto:
- New Arrivals: `/media/product_label/original_photo/1775146668.png` (negra, texto blanco; color estimado a la vista)
- Nuevo Color: `/media/product_label/original_photo/1775153214.png` (roja, texto blanco; color estimado a la vista)

Caja 90x42, `background-size: contain` (dibujo visible cercano a 90x20). Posición medida: New Arrivals `4.8, 5.9`; Nuevo Color `5.3, 26.4`.
Hay productos con ambas (p. ej. HP HYBRID STRETCH INSULATOR).

## Círculo de descuento (`.sale-label`)
42x42, redondo, fondo `#da2128`, texto blanco 14px/800, line-height 42. A 15 del borde superior y 15 del derecho de la tarjeta (`x=153, y=15`).

## Texto
| Elemento | Posición (y) | Estilo |
|---|---|---|
| Nombre (`.product-item-link`) | bloque 273, alto mínimo 40 (2 líneas) | DinPro_Regular 12px/700, lh 13,2, tracking 0,5, mayúsculas, `#222222`. La negrita es sintética: la fuente declarada es solo regular |
| Tecnología (`.product-item-tec`) | ~319 | Fondo `#000`, texto blanco 9px/700 mayúsculas, padding 5, ancho al contenido, margen 3 arriba y 10 abajo (estilo en línea). Caja ~145x23 (calculada: texto 134,7x12,8 + padding) |
| Precio | 350 (351,8 con tecnología) | 15px/400, lh 21,4 |
| Precio actual | | `#1c1c1c` |
| Precio anterior (`.old-price`) | misma línea, **a la izquierda** del actual | `#878787`, tachado |

La tecnología pide `DINPro-Bold`, que no está declarada (la declarada es `DinPro_Bold`): se ve con la fuente de reemplazo (Helvetica/Arial).

## Tallas
- Fila de 34 de alto, `y≈381`.
- Cada opción: alto 35, ancho según texto (S 29, M 32), padding lateral 10, borde 1px `#cccccc`, fondo blanco, texto `#000` 12px/600. Contiguas (bordes superpuestos).

## Colores
- 10 bajo las tallas, `y≈425`. Miniatura 40x60, borde 1px `#cccccc`, la foto como fondo.
- Color con descuento: insignia "%" de 16x16, redonda, `#d71920`, blanca 10px/700, arriba a la derecha (desfase -7).

## Más de 4 opciones
Se muestran 4 tallas y 4 colores; luego el texto **"Más"** (12px, `#8e8e8e`, 22x17) a la derecha de la fila.
Qué hace al pulsarlo: no observado.
![Más](../screens/tarjeta-1440-mas-opciones.png)

## Estados

| Elemento | Estado | Cambio | Captura |
|---|---|---|---|
| Imagen | hover | Velo negro al 30% (0,3s). Aparecen corazón y botón. **No** cambia a otra foto | `tarjeta-1440-con-descuento-hover.png` |
| Imagen con descuento | hover | El círculo -23% deja de verse | ídem |
| Botón "Agregar al Carro" | oculto → visible | Píldora 138,6x40, radio 40, blanco, texto `#222` 12px; centrado (`x=43, y=110`), sube 20 al aparecer, 0,3s | ídem |
| Botón | hover | Fondo `#222`, texto blanco | `…-hover-boton-carro.png` |
| Lista de deseos | visible | Corazón blanco 18px en caja 46x43, esquina superior izquierda; escala de 0 a 1 | `…-con-descuento-hover.png` |
| Lista de deseos | hover | Corazón `#da2128` | `…-hover-deseos.png` |
| Nombre | hover | Texto `#da2128` | `…-hover-nombre.png` |
| Talla | hover | Halo `0 0 0 3px rgba(0,0,0,.15)`; tooltip con la talla | `…-hover-talla.png` |
| Color | hover | Mismo halo; tooltip 112x121, blanco, borde 1px `#adadad`, radio 4, foto 110x90 y nombre 12px | `…-hover-color.png` |
| Talla y color | seleccionado | Mismo halo, permanente (`aria-checked=true`). Al elegir color **cambia la foto** de la tarjeta; el precio no cambió en este caso | `…-seleccionado.png` |
| Nombre | foco (teclado) | Sin cambio visible | `…-foco-nombre.png` |
| Grupo de tallas | foco (teclado) | Sin contorno ni sombra | `…-foco-tallas.png` |
| Botón, corazón | foco | No observado |
| Talla o color agotado / deshabilitado | | No observado |
| Cargando, error, producto sin imagen | | No observado |

## Comportamiento y contenido
- Etiqueta "New Arrivals" tapa parte del corazón en hover (ver `…-sin-descuento-hover.png`).
- Nombres de color: aparecen como "596 PAGODA BLUE" o solo número ("561").
- El botón "Agregar al Carro" no se pulsó.

## Fuente
DinPro (`/static/frontend/Mgs/claue/es_CL/fonts/`: `dinpro-regular`, `-medium`, `-bold`, en `.woff` y `.ttf`). No descargada. Ver licencias en el README final.
Alternativa libre sugerida (a juicio, no medida): **D-DIN**, o Barlow.

## 390
- Tarjeta 195 (165 útiles). Imagen en caja 165x260; se ve recortada a los lados (~165x195, a la vista).
- Tipografías, tallas (29-32x35), colores (40x60), círculo (42) y etiquetas (90x42) sin cambios.
- "Nuevo Color" en `5, 19`.
- Sin mouse no hay velo ni botón "Agregar al Carro"; comportamiento táctil: no observado.

Capturas: `tarjeta-390-*.png`.
