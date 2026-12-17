from datetime import timedelta

from odoo import api, fields, models
from odoo.exceptions import UserError

# a form that is saved or refreshed is read again: one line is enough for it
SAME_OPENING = timedelta(minutes=5)


class OmHealthAccessLog(models.Model):
    """Who opened the file of a patient. Written by the system only, never changed or deleted."""
    _name = 'om.health.access.log'
    _description = "Access to a Patient File"
    _order = 'id desc'
    _rec_name = 'patient_id'

    date = fields.Datetime(required=True, readonly=True, index=True, default=lambda self: fields.Datetime.now())
    user_id = fields.Many2one('res.users', required=True, readonly=True, index=True, ondelete='restrict')
    patient_id = fields.Many2one('om.health.patient', required=True, readonly=True, index=True, ondelete='restrict')
    company_id = fields.Many2one('res.company', readonly=True)
    kind = fields.Selection(
        [
            ('open', "Opened"),
            ('export', "Exported"),
            ('print', "Printed"),
            ('emergency', "Emergency access"),
            ('merge', "Merged"),
        ],
        required=True,
        readonly=True,
        index=True,
    )
    res_model = fields.Char(string="Document Model", readonly=True)
    res_id = fields.Many2oneReference(string="Document ID", model_field='res_model', readonly=True)
    note = fields.Char(readonly=True)

    _last_opening_idx = models.Index('(patient_id, user_id, kind, date)')

    def write(self, vals):
        raise UserError(self.env._("The access log cannot be changed."))

    def unlink(self):
        raise UserError(self.env._("The access log cannot be deleted."))

    @api.model
    def _log(self, patients_by_document, kind, note=False):
        """Log the access of the current user.

        :param dict patients_by_document: document (a record) -> patients
        """
        now = fields.Datetime.now()
        rows = [
            (document._name, document.id, patient.id)
            for document, patients in patients_by_document.items()
            for patient in patients
        ]
        if not rows:
            return
        known = set()
        if kind == 'open':
            known = {
                (line.res_model, line.res_id, line.patient_id.id)
                for line in self.sudo().search(
                    [
                        ('user_id', '=', self.env.uid),
                        ('kind', '=', 'open'),
                        ('date', '>', now - SAME_OPENING),
                        ('patient_id', 'in', list({row[2] for row in rows})),
                    ]
                )
            }
        self.sudo().create(
            [
                {
                    'date': now,
                    'user_id': self.env.uid,
                    'patient_id': patient_id,
                    'company_id': self.env.company.id,
                    'kind': kind,
                    'res_model': res_model,
                    'res_id': res_id,
                    'note': note,
                }
                for res_model, res_id, patient_id in rows
                if (res_model, res_id, patient_id) not in known
            ]
        )
