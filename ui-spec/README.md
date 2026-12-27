# UI spec: Helly Hansen Chile (demo para Odoo 18)
Relevado el 2026-12-27, con autorización del cliente, solo sobre el sitio público.

## Cubierto
- Páginas: categoría *Vestuario Hombre* y ficha *SEVEN J JACKET*, a 1440x900 y 390x844.
- `components/`: 11 componentes. `tokens.json`: colores, tipografía, espaciados, radios, sombras, bordes y breakpoints.
- `screens/`: páginas completas y capturas por componente.
- `data/`: 10 productos, 75 variantes, imagen principal de cada uno y galería completa de SEVEN J JACKET (16 fotos, 2 colores).

## Datos
- Fuente: el JSON incrustado en cada ficha (`window.hhSwatchInitConfig`).
- `productos.csv`: `description_ecommerce` es el texto de "Mas información" (texto plano). `image_1920` apunta al original sin caché (1500 o 1920 px).
- `variantes.csv`: un renglón por talla y color que la ficha ofrece. No indica qué combinaciones existen ni el stock. Es probable que las opciones agotadas no aparezcan.
- `productos_detalle.csv` (extra): descripción corta, tecnología y características.
- **Colores que son solo un número** (nombre por confirmar), tal como los publica el sitio:
  - HH BOX HOODIE (`demo_hh_54526`): 98, 494, 3
  - CITY COACH JACKET (`demo_hh_54615`): 601, 78
  - ESCAPE JACKET (`demo_hh_54332`): 601, 764
  - CREW HOODED PILE JACKET (`demo_hh_34526`): 507
  - VIKA TUR SHORTS (`demo_hh_63274`): 431, 876, 787, 601
  - SKOG GRAPHIC T-SHIRT (`demo_hh_63082`): 860, 399, 472
  - SEVEN J JACKET (`demo_hh_62047`): 561
- Los nombres repetidos entre productos (p. ej. `990 BLACK`) se conservan con su código.
- Solo SEVEN J JACKET tiene descuento entre los 10.

## No observado o fuera de alcance
- Home, buscador (resultados), cuenta, carrito, checkout y página de guía de tallas.
- Tallas o colores agotados; estados deshabilitado, cargando y error.
- Filtro aplicado; página 2; efecto del enlace "Más".
- Agregar al carro (no se pulsó) y su respuesta; envío del newsletter.
- Comportamiento táctil real (390 se emuló solo por ancho); ancho 768.
- Hover y foco de enlaces del menú y migas; duración de la rotación de la barra.
- El popup "Oferta destacada" se cerró y se dejó fuera a propósito.

## Licencias por confirmar
| Recurso | Nota | Alternativa libre |
|---|---|---|
| DinPro (regular, medium, bold; `/static/frontend/Mgs/claue/es_CL/fonts/`) | Fuente comercial. No descargada | D-DIN o Barlow |
| Pe-icon-7-stroke | Íconos de Pixeden | Font Awesome Free o Lucide |
| Font Awesome | Verificar versión | ya es libre en su edición Free |
| Tema Magento (Mgs "Claue") | No se copió HTML, CSS ni JS | tema propio |
| Logo, fotos de producto, PNG "New Arrivals" y "Nuevo Color" | Propiedad de la marca; usar solo con permiso del cliente | |

## Las 5 características que más identifican la tienda (orden para la demo)
1. **Cabecera**: barra negra rotativa sobre franja roja `#da2128`, logo HH blanco y menú en mayúsculas.
2. **Tarjeta de producto**: foto sobre gris claro, nombre en mayúsculas y **tallas y colores visibles en el listado**.
3. **Señales comerciales**: etiquetas "New Arrivals" (negra) y "Nuevo Color" (roja), círculo de descuento, "%" por color y precio anterior tachado.
4. **Tipografía DIN con rojo como único acento**, sobre blanco y gris.
5. **Ficha**: miniaturas verticales, colores con foto que cambian la galería y botón rojo rectangular.

## Problemas actuales (decidir si se replican)
- Sin indicador de foco en nombre, tallas, botón ni campos.
- Texto gris claro (`#8e8e8e`, `#b1b1b1`) en 12px: probable contraste insuficiente (no se calculó).
- El header no queda fijo en móvil.
- El círculo de descuento tapa la etiqueta en la ficha; "New Arrivals" tapa el corazón en la tarjeta.
- La etiqueta de tecnología pide una fuente mal nombrada.
- "107 products" en inglés, "Gender" sin traducir, "Mas" sin tilde, dominio mal escrito en "Cambios y devoluciones".
- "+" desalineados en el menú móvil; "Ordenar por Posic" cortado a 390.

## Funciones de extensiones que quizás no existan en Odoo
Etiquetas de imagen por producto (`bss-label`), filtros por capas con rango de precio y descuento, selector de talla y color en el listado, tooltip con foto del color y popup flotante de oferta.
