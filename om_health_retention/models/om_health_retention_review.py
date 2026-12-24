from odoo import api, fields, models


class OmHealthRetentionReview(models.Model):
    """A patient file whose retention period has ended. Being listed deletes nothing: a health
    manager decides what to do with it."""
    _name = 'om.health.retention.review'
    _description = "File to Review"
    _inherit = ['om.health.audit.mixin']
    _order = 'end_date, id'
    _rec_name = 'patient_id'

    patient_id = fields.Many2one(
        'om.health.patient', required=True, readonly=True, index=True, ondelete='restrict'
    )
    rule_id = fields.Many2one(
        'om.health.retention.rule',
        string="Rule",
        required=True,
        readonly=True,
        ondelete='restrict',
        help="The rule that keeps the file the longest.",
    )
    end_date = fields.Date(string="Ended On", required=True, readonly=True, index=True)

    _patient_unique = models.Constraint('UNIQUE (patient_id)', "A file is listed once.")

    @api.model
    def _cron_list_due_records(self):
        """Keep the list in line with the rules: list the files whose period has ended, and take off
        the ones that a new visit or a changed rule keeps again. Nothing is archived or erased here."""
        today = fields.Date.context_today(self)
        rules = self.env['om.health.retention.rule'].search([('kind', '=', 'patient_file')])
        due = {}
        if rules:
            # a merged file is only a pointer to the file it was merged into
            for patient in self.env['om.health.patient'].search([('merged_into_id', '=', False)]):
                rule, end_date = rules._longest_end(patient)
                if rule and end_date <= today:
                    due[patient.id] = {'rule_id': rule.id, 'end_date': end_date}

        listed = {review.patient_id.id: review for review in self.search([])}
        self.browse([review.id for patient_id, review in listed.items() if patient_id not in due]).unlink()
        for patient_id, values in due.items():
            review = listed.get(patient_id)
            if not review:
                self.create({'patient_id': patient_id, **values})
            elif review.rule_id.id != values['rule_id'] or review.end_date != values['end_date']:
                review.write(values)
