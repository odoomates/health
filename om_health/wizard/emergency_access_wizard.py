import re
from datetime import timedelta

from odoo import fields, models
from odoo.exceptions import AccessError, UserError

MIN_REASON = 10


class OmHealthEmergencyAccessWizard(models.TransientModel):
    _name = 'om.health.emergency.access.wizard'
    _description = "Open a Patient File in an Emergency"

    number = fields.Char(string="Record Number or Identifier")
    name = fields.Char(string="Full Name")
    birth_date = fields.Date()
    reason = fields.Text(required=True)

    def _find_patient(self):
        """The one patient that matches. Nothing is said on the others, so the files cannot be guessed here."""
        self.ensure_one()
        Patient = self.env['om.health.patient'].sudo()
        company_domain = [('company_id', 'in', [False, *self.env.companies.ids])]
        if number := (self.number or '').strip():
            patient = Patient.search(
                [*company_domain, '|', ('record_number', '=', number), ('identifier_ids.value', '=', number)], limit=2
            )
        elif self.name and self.birth_date:
            name = re.sub(r'([\\%_])', r'\\\1', self.name.strip())  # no wildcard
            patient = Patient.search(
                [*company_domain, ('name', '=ilike', name), ('birth_date', '=', self.birth_date)], limit=2
            )
        else:
            raise UserError(self.env._("Give the number, or the full name and the date of birth."))
        if len(patient) != 1:
            raise UserError(self.env._("No single patient found. Please check what you typed."))
        return patient

    def action_open(self):
        self.ensure_one()
        if not self.env.user.has_group('om_health.group_health_clinical'):
            raise AccessError(self.env._("The emergency access is for practitioners and nurses."))
        reason = (self.reason or '').strip()
        if len(reason) < MIN_REASON:
            raise UserError(self.env._("Please explain the reason in some words."))
        patient = self._find_patient()
        self.env['om.health.emergency.access'].sudo().create(
            {
                'user_id': self.env.uid,
                'patient_id': patient.id,
                'reason': reason,
                'date_end': fields.Datetime.now() + timedelta(hours=self.env.company.sudo().health_emergency_hours),
                'company_id': self.env.company.id,
            }
        )
        self.env['om.health.access.log']._log({patient: patient}, 'emergency', note=reason)
        return {
            'type': 'ir.actions.act_window',
            'res_model': 'om.health.patient',
            'res_id': patient.id,
            'views': [(False, 'form')],
        }
