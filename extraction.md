# Resumen de la extracción: Helly Hansen Chile

Relevamiento del UX/UI para una demo comercial en Odoo 18, hecho el 2026-12-27 con autorización del cliente. El detalle está en `README.md`.

## Alcance
- **Categoría:** https://www.hellyhansenchile.cl/hombre/vestuario-hombre.html
- **Producto:** https://www.hellyhansenchile.cl/hombre/vestuario-hombre/seven-j-jacket.html
- **Anchos:** 1440x900 y 390x844.
- Para los datos se visitaron además las fichas de los otros 9 productos.
- No se agregaron productos al carro, no se enviaron formularios ni se inició sesión. El sitio no bloqueó el acceso.

## Entregables
| Ruta | Contenido |
|---|---|
| `data/productos.csv` | 10 productos |
| `data/variantes.csv` | 75 renglones de talla y color |
| `data/productos_detalle.csv` | Descripción corta, tecnología y características (archivo extra) |
| `data/images/` | 10 imágenes principales y 16 fotos de la galería de SEVEN J JACKET |
| `components/` | 11 componentes con medidas y estados |
| `tokens.json` | Colores, tipografías, espaciados, radios, sombras, bordes y breakpoints |
| `screens/` | 72 capturas |

## Diseño en pocas líneas
- **Color:** rojo `#da2128` como único acento, sobre blanco, gris `#f6f6f8` y texto `#222222`.
- **Fuente:** DinPro.
- **Cabecera:** barra negra con 5 mensajes que rotan cada ~4 s y franja roja. Queda fija al hacer scroll en escritorio, no en móvil.
- **Grilla:** 4 columnas a 1440 y 2 a 390, con 30 px de separación.
- **Tarjeta:** foto, etiquetas "New Arrivals" y "Nuevo Color", círculo de descuento, tallas y colores visibles en el listado.
- **Ficha:** miniaturas verticales; al elegir un color cambia la galería, no el precio ni el código.
- **Móvil:** menú y filtros en paneles laterales, y las pestañas pasan a acordeón.

## Cómo se obtuvieron los datos
- Variantes, precios y galerías salen del JSON incrustado en cada ficha (`window.hhSwatchInitConfig`).
- Las medidas salen del navegador (`getComputedStyle` y `getBoundingClientRect`). Lo apreciado a la vista está indicado como tal.
- No se copió HTML, CSS ni JavaScript del tema.

## Decisiones a revisar
- `description_ecommerce` usa el texto largo de "Mas información".
- Las variantes van por atributo: no indican combinaciones ni stock.

## Pendiente de confirmar con el cliente
- Nombres de los colores que son solo un número (lista en `README.md`).
- Licencia de DinPro (no descargada; alternativas: D-DIN o Barlow) y de los íconos.
- Permiso de uso del logo, las fotos y las etiquetas.
- Vigencia de los mensajes de temporada de la barra negra.

## No observado
- Tallas o colores agotados, estados deshabilitado, cargando y error.
- Filtros aplicados, página 2 y el enlace "Más".
- Comportamiento táctil real y ancho 768.
- Home, resultados de búsqueda, cuenta, carrito, checkout y guía de tallas (fuera de alcance).

## Nota técnica
El contenedor `mcp-playwright` no podía escribir en `/output` (la carpeta era de `root`). Se cambió su dueño a `node`; si se recrea el volumen, puede repetirse.
