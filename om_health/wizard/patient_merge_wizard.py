from odoo import fields, models


class OmHealthPatientMergeWizard(models.TransientModel):
    _name = 'om.health.patient.merge.wizard'
    _description = "Merge Two Patient Files"

    patient_id = fields.Many2one('om.health.patient', string="File to Keep", required=True)
    source_id = fields.Many2one(
        'om.health.patient', string="Duplicate", required=True, domain="[('id', '!=', patient_id)]"
    )

    def action_merge(self):
        self.ensure_one()
        self.source_id._merge_into(self.patient_id)
        return {
            'type': 'ir.actions.act_window',
            'res_model': 'om.health.patient',
            'res_id': self.patient_id.id,
            'views': [(False, 'form')],
        }
