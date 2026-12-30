from odoo import models


class Website(models.Model):
    _inherit = 'website'

    def _tc_category(self, name):
        return self.env['product.public.category'].search(
            [('name', '=ilike', name)] + self.website_domain(), limit=1)

    def _tc_category_url(self, name):
        """Enlace a la categoría; a la tienda completa si no existe o está vacía."""
        category = self._tc_category(name)
        if category and self._tc_products_in(category, 1):
            return '/shop/category/%s' % self.env['ir.http']._slug(category)
        return '/shop'

    def _tc_products_in(self, category=None, limit=16):
        domain = self.sale_product_domain() + [('is_published', '=', True)]
        if category:
            domain.append(('public_categ_ids', 'child_of', category.id))
        return self.env['product.template'].search(
            domain, order='website_sequence, id desc', limit=limit)

    def _tc_home_tabs(self):
        """Pestañas del carrusel de la portada: (título, productos, precios)."""
        men = self._tc_category('Hombre')
        women = self._tc_category('Mujer')
        men_products = self._tc_products_in(men) if men else self.env['product.template']
        # Sin categorías cargadas se muestran los productos publicados, para no dejar la portada vacía
        if not men_products:
            men_products = self._tc_products_in()
        women_products = self._tc_products_in(women) if women else self.env['product.template']
        return [
            (title, products, products._get_sales_prices(self) if products else {})
            for title, products in (('Para ellos', men_products), ('Para ellas', women_products))
        ]
