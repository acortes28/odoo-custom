# odoo-custom

Demo comercial de una tienda en línea sobre **Odoo 18 Community**, que replica el diseño de Helly Hansen Chile. La personalización está en el módulo [`addons/tienda_custom`](addons/tienda_custom), que hereda de `website_sale` sin modificar el código de Odoo.

> Entorno de desarrollo local. Las claves de `compose.yml` y `config/odoo.conf` no sirven para producción.

## Requisitos

- Docker con Docker Compose.
- El puerto `8069` libre.

## Puesta en marcha

Con una base nueva:

```bash
docker compose up -d db
docker compose run --rm odoo -d odoo_shop -i tienda_custom --load-language=es_CL --stop-after-init
docker compose up -d odoo
```

La instalación incluye `website_sale` y `website_sale_stock`. La tienda queda en <http://localhost:8069/shop>. En una base nueva, el usuario y la clave iniciales son `admin` / `admin`.

Si la base ya existe, basta con `docker compose up -d`.

El repositorio **no incluye la base de datos**: productos, categorías, stock y configuración del sitio se cargan aparte. En [`ui-spec/data`](ui-spec/data) están los datos de referencia (productos, variantes e imágenes).

## Servicios

| Servicio | Contenedor | Imagen | Notas |
|---|---|---|---|
| `odoo` | `odoo-app` | `odoo:18.0` | Publicado solo en `127.0.0.1:8069`, con `--dev=reload,xml` |
| `db` | `odoo-db` | `postgres:17` | Sin puerto publicado |

Los datos persisten en los volúmenes `postgres-data` y `odoo-data`. `./addons` se monta en `/mnt/extra-addons`.

## Uso diario

Aplicar cambios del módulo (vistas, manifest, modelos o assets):

```bash
docker compose stop odoo
docker compose run --rm odoo -d odoo_shop -u tienda_custom --stop-after-init
docker compose up -d odoo
```

Otros comandos:

```bash
docker compose logs -f odoo   # ver logs
docker compose down           # detener (conserva los datos)
```

`docker compose down -v` **borra la base de datos y los archivos** de Odoo.

Para depurar SCSS y JavaScript, abre la tienda con `?debug=assets`.

## Estructura

```text
.
├── compose.yml
├── config/odoo.conf
└── addons/tienda_custom/
    ├── controllers/     # filtro por descuento y conteos de la tienda
    ├── models/          # portada (website) y stock (product.template)
    ├── views/           # plantillas QWeb
    └── static/src/      # scss, js e imágenes
```

## Qué personaliza `tienda_custom`

| Zona | Cambios |
|---|---|
| General | Colores y fuente Barlow, barra de mensajes, header con buscador, newsletter y footer |
| Portada | Carrusel, "Los más vendidos" (Para ellos / Para ellas), banners y campaña |
| Catálogo | Filtros de precio, tecnología, descuento y atributos; tarjetas con tallas, colores y porcentaje de descuento |
| Ficha | Galería vertical, pestañas (acordeón en móvil), código copiable, envíos y devoluciones |
| Stock | Ficha y tarjetas muestran solo lo disponible |

La correspondencia entre cada componente del diseño y su plantilla de Odoo está en [`ui-spec/mapping.md`](ui-spec/mapping.md).

## Configuración que la tienda espera

- **Categorías de eCommerce:** `Hombre`, `Mujer`, `Niño`, `Calzado`, `Accesorios` y `Equipamiento`. Si falta una o está vacía, su enlace lleva a la tienda completa.
- **Atributo de tallas:** debe llamarse `Talla` y mostrarse como píldoras para que se oculten las tallas sin stock.
- **Etiquetas de producto:** las visibles en eCommerce se muestran en las tarjetas y en el filtro "Tecnologia".
- **Descuentos:** el filtro "Descuento" usa el precio de comparación del producto.

## Variantes sin stock

La regla se aplica en el sitio web a productos **almacenables** y con **"Vender sin existencias" desactivado**:

- Un color o talla sin stock en ninguna variante no aparece, ni en la ficha ni en la tarjeta.
- En la ficha, las tallas sin stock para el color elegido se ocultan.
- Los colores sin stock para la talla elegida se ven atenuados y se pueden pulsar.
- La ficha abre en una variante con stock.
- Un producto agotado por completo mantiene el comportamiento estándar de Odoo.

## Limitaciones conocidas

- Los filtros del catálogo no consideran el stock.
- "Los más vendidos" ordena por la secuencia del sitio, no por ventas.
- "Suscribir" lleva a la página de contacto; la suscripción real requiere `website_mass_mailing`.
- Varios enlaces del footer aún no tienen destino.
- Barlow reemplaza a DinPro mientras no se confirme la licencia.
- Si el atributo de color usa el tipo de visualización "Color", Odoo marca los no disponibles con un círculo tachado en vez de atenuarlos.
- El carrito, el checkout y la cuenta usan el diseño estándar de Odoo.

## Antes de publicar

Confirmar con el cliente el permiso de uso del logo, las fotografías y las etiquetas de marca. Los textos comerciales (envíos, cuotas y descuentos) están escritos en las plantillas y deben revisarse.

## Documentación relacionada

- [`extraction.md`](extraction.md): resumen del relevamiento.
- [`ecommerce.md`](ecommerce.md): notas iniciales sobre el eCommerce de Odoo (describe una versión anterior del módulo).
- [`playground.md`](playground.md): notas sobre creación de módulos.
