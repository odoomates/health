from odoo import fields, models


class ResCompany(models.Model):
    _inherit = 'res.company'

    health_care_scope = fields.Selection(
        [
            ('team', "Only the patients they take care of"),
            ('all', "All the patients"),
        ],
        string="Practitioners and Nurses See",
        required=True,
        default='team',
    )
    health_emergency_hours = fields.Integer(string="Hours of an Emergency Access", default=4, required=True)

    _health_emergency_hours_positive = models.Constraint(
        'CHECK (health_emergency_hours BETWEEN 1 AND 72)', "An emergency access lasts from 1 to 72 hours."
    )
