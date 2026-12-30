from collections import Counter

from odoo.http import request

from odoo.addons.website_sale.controllers.main import WebsiteSale


def _discount(product):
    """Porcentaje de descuento según el precio de comparación del producto."""
    compare = product.compare_list_price
    if compare > product.list_price:
        return int(round((compare - product.list_price) * 100 / compare))
    return 0


def _selected_discounts():
    values = request.httprequest.args.getlist('discount')
    return [value for value in values if value.isdecimal()]


class TiendaWebsiteSale(WebsiteSale):

    def _shop_get_query_url_kwargs(self, category, search, min_price, max_price, **post):
        values = super()._shop_get_query_url_kwargs(category, search, min_price, max_price, **post)
        values['discount'] = _selected_discounts()
        return values

    def _shop_lookup_products(self, attrib_set, options, post, search, website):
        fuzzy_term, count, products = super()._shop_lookup_products(
            attrib_set, options, post, search, website)
        # Los conteos de descuento se calculan antes de filtrar, para permitir marcar varios
        request.tc_discounts = Counter(filter(None, map(_discount, products.sudo())))
        selected = {int(value) for value in _selected_discounts()}
        if selected:
            # post es el mismo diccionario que usa el paginador
            post['discount'] = _selected_discounts()
            ids = [p.id for p in products.sudo() if _discount(p) in selected]
            products = products.browse(ids).with_context(products.env.context)
            count = len(ids)
        return fuzzy_term, count, products

    def _get_additional_extra_shop_values(self, values, **post):
        result = super()._get_additional_extra_shop_values(values, **post)
        value_counts, tag_counts = Counter(), Counter()
        for product in values['search_product'].sudo():
            ptavs = product.valid_product_template_attribute_line_ids.product_template_value_ids
            value_counts.update(ptavs._only_active().product_attribute_value_id.ids)
            tag_counts.update(product.product_tag_ids.filtered('visible_on_ecommerce').ids)
        discounts = getattr(request, 'tc_discounts', Counter())
        selected = {int(value) for value in _selected_discounts()}
        result.update({
            'tc_value_counts': value_counts,
            'tc_tag_counts': tag_counts,
            'tc_tags': request.env['product.tag'].sudo().browse(
                [tag_id for tag_id, _count in tag_counts.most_common()]
                + [tag_id for tag_id in (values.get('tags') or []) if tag_id not in tag_counts]),
            'tc_discounts': [
                (percent, discounts[percent], percent in selected)
                for percent in sorted(set(discounts) | selected, key=lambda p: (-discounts[p], p))
            ],
        })
        return result
