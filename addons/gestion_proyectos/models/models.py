from odoo import fields, models


class Proyecto(models.Model):

    _name = "gestion.proyecto"
    _description = "Proyecto interno"

    name = fields.Char(
        string="Nombre",
        required=True
    )

    description = fields.Text(
        string="Descripción"
    )

    responsable_id = fields.Many2one(
        "res.users",
        string="Responsable"
    )

    fecha_inicio = fields.Date(
        string="Fecha de inicio"
    )

    estado = fields.Selection(
        [
            ("borrador", "Borrador"),
            ("activo", "Activo"),
            ("finalizado", "Finalizado")
        ],
        string="Estado",
        default="borrador",
        required=True
    )