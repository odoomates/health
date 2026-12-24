from odoo import fields, models


class ResCompany(models.Model):
    _inherit = 'res.company'

    health_adult_age = fields.Integer(
        string="Age of an Adult",
        default=18,
        required=True,
        help="A retention rule can count from the day a patient becomes an adult. A country sets its own age.",
    )

    _health_adult_age_positive = models.Constraint('CHECK (health_adult_age > 0)', "The age of an adult must be positive.")
