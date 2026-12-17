from odoo import api, fields, models
from odoo.exceptions import ValidationError


class OmHealthLocation(models.Model):
    """The places of care, from the facility to the bed."""
    _name = 'om.health.location'
    _description = "Place of Care"
    _parent_store = True
    _order = 'complete_name'
    _rec_name = 'complete_name'

    name = fields.Char(required=True)
    complete_name = fields.Char(compute='_compute_complete_name', store=True, recursive=True)
    kind = fields.Selection(
        [
            ('facility', "Facility"),
            ('building', "Building"),
            ('ward', "Ward"),
            ('room', "Room"),
            ('bed', "Bed"),
        ],
        required=True,
        default='room',
    )
    parent_id = fields.Many2one(
        'om.health.location', string="Inside", index=True, ondelete='restrict', check_company=True
    )
    parent_path = fields.Char(index=True)
    child_ids = fields.One2many('om.health.location', 'parent_id', string="Places Inside")
    company_id = fields.Many2one('res.company', required=True, index=True, default=lambda self: self.env.company)
    active = fields.Boolean(default=True)

    @api.depends('name', 'parent_id.complete_name')
    def _compute_complete_name(self):
        for location in self:
            location.complete_name = ' / '.join(filter(None, [location.parent_id.complete_name, location.name]))

    @api.constrains('parent_id')
    def _check_parent(self):
        if self._has_cycle():
            raise ValidationError(self.env._("A place cannot be inside itself."))
