from dateutil.relativedelta import relativedelta

from odoo import fields, models


class OmHealthRetentionRule(models.Model):
    """How long a kind of record is kept, counted from a date. The core gives the rules a place;
    a country module adds the rules of its law as data. This is configuration, not patient data."""
    _name = 'om.health.retention.rule'
    _description = "Retention Rule"
    _order = 'kind, name, id'

    name = fields.Char(required=True, translate=True)
    kind = fields.Selection(
        [('patient_file', "Patient File")],
        string="Kind of Record",
        required=True,
        default='patient_file',
        help="Other apps add the kinds of record they bring.",
    )
    date_source = fields.Selection(
        [
            ('last_visit', "Last Visit"),
            ('adult', "Day of Becoming an Adult"),
        ],
        string="Count From",
        required=True,
        default='last_visit',
        help="Last visit: each new visit with any practitioner of the same company extends the period.",
    )
    amount = fields.Integer(string="Keep For", required=True, default=1)
    unit = fields.Selection(
        [('days', "Days"), ('months', "Months"), ('years', "Years")], required=True, default='years'
    )
    company_id = fields.Many2one('res.company', help="Empty: the rule is for all the companies.")
    active = fields.Boolean(default=True)

    _amount_positive = models.Constraint('CHECK (amount > 0)', "A record is kept for at least one day.")

    def _start_date(self, patient):
        """The date this rule counts from, or False when the patient has none."""
        self.ensure_one()
        if self.date_source == 'last_visit':
            return patient.last_visit_date.date() if patient.last_visit_date else False
        if self.date_source == 'adult' and patient.birth_date:
            age = (patient.company_id or self.env.company).health_adult_age
            return patient.birth_date + relativedelta(years=age)
        return False

    def _end_date(self, patient):
        """The day the period of this rule ends for this patient, or False when it has no start."""
        self.ensure_one()
        start = self._start_date(patient)
        return start + relativedelta(**{self.unit: self.amount}) if start else False

    def _longest_end(self, patient):
        """The rule that keeps the file the longest, and the day its period ends.

        A rule without a date to count from cannot say when its period ends. The file is then not
        listed: it must never be listed before a rule that still applies would let it go.
        """
        longest, longest_end = self.browse(), False
        for rule in self.filtered(
            # a file shared by all the companies follows the rules of every company
            lambda rule: not rule.company_id or not patient.company_id or rule.company_id == patient.company_id
        ):
            end = rule._end_date(patient)
            if not end:
                return self.browse(), False
            if not longest_end or end > longest_end:
                longest, longest_end = rule, end
        return longest, longest_end
