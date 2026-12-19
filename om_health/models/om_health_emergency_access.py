from markupsafe import Markup

from odoo import api, fields, models


class OmHealthEmergencyAccess(models.Model):
    """A practitioner opened the file of a patient who is not theirs, for some hours and with a reason."""
    _name = 'om.health.emergency.access'
    _description = "Emergency Access to a Patient File"
    _inherit = ['mail.thread']
    _order = 'id desc'

    user_id = fields.Many2one('res.users', required=True, readonly=True, index=True, ondelete='restrict')
    patient_id = fields.Many2one('om.health.patient', required=True, readonly=True, index=True, ondelete='restrict')
    reason = fields.Text(required=True, readonly=True)
    date_end = fields.Datetime(string="Until", required=True, readonly=True)
    company_id = fields.Many2one('res.company', required=True, readonly=True)

    @api.depends('patient_id.record_number')
    def _compute_display_name(self):
        # the number and not the name: it is in the emails to the managers
        for access in self:
            access.display_name = self.env._("Emergency access to %s", access.patient_id.record_number)

    @api.model_create_multi
    def create(self, vals_list):
        accesses = super().create(vals_list)
        for access in accesses:
            access._notify_managers()
        return accesses

    def _notify_managers(self):
        self.ensure_one()
        managers = self.env.ref('om_health.group_health_manager').sudo().all_user_ids.filtered(
            lambda user: user.active and self.company_id in user.company_ids and user != self.user_id
        )
        if managers:
            # the record number only: this message may leave by email
            self.message_notify(
                partner_ids=managers.partner_id.ids,
                subject=self.env._("Emergency access to a patient file"),
                body=Markup('<p>%s</p>') % self.env._(
                    "%(user)s opened the file %(number)s with the emergency access. Please check the reason.",
                    user=self.user_id.name,
                    number=self.patient_id.record_number,
                ),
            )
