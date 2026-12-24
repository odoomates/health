from odoo import api, fields, models


class OmHealthPatient(models.Model):
    _inherit = 'om.health.patient'

    last_visit_date = fields.Datetime(
        compute='_compute_last_visit_date',
        store=True,
        groups='om_health.group_health_clinical,om_health.group_health_manager',
        help="When the latest finished visit ended, with any practitioner of the same company.",
    )

    @api.depends('company_id', 'encounter_ids.state', 'encounter_ids.date_end', 'encounter_ids.company_id')
    def _compute_last_visit_date(self):
        for patient in self:
            # sudo: the date must not depend on who triggers the computation. A user who sees
            # only some of the visits would store a date that is too early.
            visits = patient.sudo().encounter_ids.filtered(
                lambda visit: visit.state == 'finished'
                and visit.date_end
                # a file shared by all the companies counts the visits of all of them
                and (not patient.company_id or visit.company_id == patient.company_id)
            )
            patient.last_visit_date = max(visits.mapped('date_end'), default=False)
