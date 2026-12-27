
## Crear proyecto personalizado
```
docker compose exec odoo \
  odoo scaffold gestion_proyectos /mnt/extra-addons
```


Corregir permisos si hay conflictos en al edicion de estos con VSCode
```
sudo chown -R "$(id -un)":staff addons/gestion_proyectos
```


el archivo `addons/gestion_proyectos/__manifest__.py` tenía inicialmente esta estructura
```python
# -*- coding: utf-8 -*-
{
    'name': "gestion_proyectos",

    'summary': "Short (1 phrase/line) summary of the module's purpose",

    'description': """
Long description of module's purpose
    """,

    'author': "My Company",
    'website': "https://www.yourcompany.com",

    # Categories can be used to filter modules in modules listing
    # Check https://github.com/odoo/odoo/blob/15.0/odoo/addons/base/data/ir_module_category_data.xml
    # for the full list
    'category': 'Uncategorized',
    'version': '0.1',

    # any module necessary for this one to work correctly
    'depends': ['base'],

    # always loaded
    'data': [
        # 'security/ir.model.access.csv',
        'views/views.xml',
        'views/templates.xml',
    ],
    # only loaded in demonstration mode
    'demo': [
        'demo/demo.xml',
    ],
}
```


el archivo ``tenía inicialmente esta estructura
```python
# -*- coding: utf-8 -*-

# from odoo import models, fields, api


# class gestion_proyectos(models.Model):
#     _name = 'gestion_proyectos.gestion_proyectos'
#     _description = 'gestion_proyectos.gestion_proyectos'

#     name = fields.Char()
#     value = fields.Integer()
#     value2 = fields.Float(compute="_value_pc", store=True)
#     description = fields.Text()
#
#     @api.depends('value')
#     def _value_pc(self):
#         for record in self:
#             record.value2 = float(record.value) / 100
```


## Crear e-commerce

```bash
docker compose stop odoo

docker compose run --rm odoo \
  -d odoo_shop \
  -i website_sale,website_sale_stock \
  --stop-after-init

docker compose up -d odoo
```