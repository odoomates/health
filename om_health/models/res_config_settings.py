from odoo import fields, models


class ResConfigSettings(models.TransientModel):
    _inherit = 'res.config.settings'

    health_care_scope = fields.Selection(related='company_id.health_care_scope', readonly=False, required=True)
    health_emergency_hours = fields.Integer(related='company_id.health_emergency_hours', readonly=False)
