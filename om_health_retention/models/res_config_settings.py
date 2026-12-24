from odoo import fields, models


class ResConfigSettings(models.TransientModel):
    _inherit = 'res.config.settings'

    health_adult_age = fields.Integer(related='company_id.health_adult_age', readonly=False, required=True)
