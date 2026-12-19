import re

from odoo import api, fields, models
from odoo.exceptions import ValidationError


class OmHealthIdentifierType(models.Model):
    """What a country, or an insurer, gives to identify a patient. Countries add types, not fields."""
    _name = 'om.health.identifier.type'
    _description = "Type of Patient Identifier"
    _order = 'sequence, name'

    name = fields.Char(required=True, translate=True)
    sequence = fields.Integer(default=10)
    country_id = fields.Many2one('res.country', help="Empty: used in all countries.")
    is_unique = fields.Boolean(
        string="One Patient per Value", default=True, help="Two patients cannot have the same value."
    )
    pattern = fields.Char(
        string="Format", help="Regular expression the value has to match, for example [0-9]{12}. Empty: anything."
    )
    active = fields.Boolean(default=True)

    @api.constrains('pattern')
    def _check_pattern(self):
        for identifier_type in self:
            try:
                re.compile(identifier_type.pattern or '')
            except re.error as error:
                raise ValidationError(self.env._("The format of %s is not valid.", identifier_type.name)) from error


class OmHealthIdentifier(models.Model):
    _name = 'om.health.identifier'
    _description = "Patient Identifier"
    _inherit = ['om.health.audit.mixin']
    _order = 'type_id, id'
    _rec_name = 'value'

    patient_id = fields.Many2one('om.health.patient', required=True, index=True, ondelete='cascade')
    type_id = fields.Many2one('om.health.identifier.type', required=True, ondelete='restrict')
    value = fields.Char(string="Number", required=True, index=True)
    expiry_date = fields.Date()

    @api.model_create_multi
    def create(self, vals_list):
        return super().create([self._clean_value(vals) for vals in vals_list])

    def write(self, vals):
        return super().write(self._clean_value(vals))

    @api.model
    def _clean_value(self, vals):
        return {**vals, 'value': vals['value'].strip()} if vals.get('value') else vals

    @api.constrains('type_id', 'value', 'patient_id')
    def _check_value(self):
        for identifier in self:
            identifier_type = identifier.type_id
            if identifier_type.pattern and not re.fullmatch(identifier_type.pattern, identifier.value):
                raise ValidationError(
                    self.env._(
                        "%(value)s is not a valid %(type)s.", value=identifier.value, type=identifier_type.name
                    )
                )
            # sudo: the other patient may be one the user cannot see, so the message does not name them
            if identifier_type.is_unique and self.sudo().search_count(
                [
                    ('type_id', '=', identifier_type.id),
                    ('value', '=', identifier.value),
                    ('patient_id', '!=', identifier.patient_id.id),
                    ('patient_id.merged_into_id', '=', False),
                ],
                limit=1,
            ):
                raise ValidationError(
                    self.env._(
                        "Another patient already has the %(type)s %(value)s.",
                        type=identifier_type.name,
                        value=identifier.value,
                    )
                )
