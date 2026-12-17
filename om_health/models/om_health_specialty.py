from odoo import fields, models


class OmHealthSpecialty(models.Model):
    _name = 'om.health.specialty'
    _description = "Medical Specialty"
    _order = 'name'

    name = fields.Char(required=True, translate=True)
    active = fields.Boolean(default=True)
