from odoo import models

from odoo.addons.website.models import ir_http


class ProductTemplate(models.Model):
    _inherit = "product.template"

    def _tc_variantes_agotadas(self):
        """Variantes sin stock que la tienda debe ocultar."""
        self.ensure_one()
        vacio = self.env["product.product"]
        if (
            not ir_http.get_request_website()
            or not self.is_storable
            or self.allow_out_of_stock_order
        ):
            return vacio
        variantes = self.product_variant_ids
        agotadas = variantes.filtered(lambda v: v._is_sold_out())
        return vacio if agotadas == variantes else agotadas

    def _tc_valores_visibles(self, ptavs):
        """Quita los valores sin stock en ninguna variante."""
        agotadas = self._tc_variantes_agotadas()
        if not agotadas:
            return ptavs
        disponibles = self.product_variant_ids - agotadas
        con_stock = disponibles.product_template_attribute_value_ids
        return ptavs.filtered(
            lambda v: v in con_stock or v.attribute_id.create_variant != "always"
        )

    def _get_attribute_exclusions(self, *args, **kwargs):
        """Marca como no disponibles las combinaciones sin stock."""
        res = super()._get_attribute_exclusions(*args, **kwargs)
        res["archived_combinations"] = res["archived_combinations"] + [
            tuple(v.product_template_attribute_value_ids.ids)
            for v in self._tc_variantes_agotadas()
        ]
        return res

    def _get_first_possible_combination(self, parent_combination=None, necessary_values=None):
        """Abre la ficha en una variante con stock."""
        agotadas = self._tc_variantes_agotadas()
        if agotadas:
            for combinacion in self._get_possible_combinations(parent_combination, necessary_values):
                if self._get_variant_for_combination(combinacion) not in agotadas:
                    return combinacion
        return super()._get_first_possible_combination(parent_combination, necessary_values)
