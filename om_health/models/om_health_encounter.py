from odoo import api, fields, models
from odoo.exceptions import UserError, ValidationError
from odoo.fields import Domain

OPEN_STATES = ('planned', 'arrived', 'in_progress')


class OmHealthEncounter(models.Model):
    """A visit. All that is done for a patient, and all that is charged, belongs to one."""
    _name = 'om.health.encounter'
    _description = "Visit"
    _inherit = ['om.health.audit.mixin', 'mail.thread', 'mail.activity.mixin']
    _order = 'date desc, id desc'

    _health_identity_fields = frozenset(
        {
            'id', 'display_name', 'create_date', 'write_date', 'name', 'patient_id', 'kind', 'state', 'date',
            'date_arrival', 'date_start', 'date_end', 'practitioner_id', 'team_ids', 'location_id', 'company_id',
            'activity_ids', 'activity_state', 'activity_exception_decoration', 'activity_exception_icon',
            'message_needaction', 'my_activity_date_deadline',
        }
    )

    name = fields.Char(string="Number", required=True, readonly=True, copy=False, default="New")
    patient_id = fields.Many2one(
        'om.health.patient', required=True, index=True, ondelete='restrict', tracking=True, check_company=True
    )
    kind = fields.Selection(
        [
            ('outpatient', "Outpatient"),
            ('emergency', "Emergency"),
            ('inpatient', "Inpatient"),
            ('home', "At Home"),
            ('remote', "Remote"),
        ],
        required=True,
        default='outpatient',
        tracking=True,
    )
    state = fields.Selection(
        [
            ('planned', "Planned"),
            ('arrived', "Arrived"),
            ('in_progress', "In Progress"),
            ('finished', "Finished"),
            ('cancelled', "Cancelled"),
        ],
        string="Status",
        required=True,
        default='planned',
        index=True,
        copy=False,
        tracking=True,
        group_expand=True,
    )
    date = fields.Datetime(string="Planned For", required=True, index=True, default=lambda self: fields.Datetime.now())
    date_arrival = fields.Datetime(string="Arrived At", readonly=True, copy=False)
    date_start = fields.Datetime(string="Started At", readonly=True, copy=False)
    date_end = fields.Datetime(string="Finished At", readonly=True, copy=False)
    practitioner_id = fields.Many2one(
        'om.health.practitioner',
        string="Practitioner",
        index=True,
        ondelete='restrict',
        tracking=True,
        default=lambda self: self._default_practitioner(),
    )
    team_ids = fields.Many2many(
        'om.health.practitioner', string="Care Team", help="Others who take part in this visit, and see it."
    )
    location_id = fields.Many2one(
        'om.health.location', string="Place", index=True, ondelete='restrict', tracking=True, check_company=True
    )
    reason = fields.Text(
        string="Reason for the Visit", groups='om_health.group_health_clinical', help="In the words of the patient."
    )
    in_my_care = fields.Boolean(compute='_compute_in_my_care', search='_search_in_my_care')
    company_id = fields.Many2one('res.company', required=True, index=True, default=lambda self: self.env.company)

    _dates_order = models.Constraint(
        'CHECK (date_end IS NULL OR date_start IS NULL OR date_end >= date_start)',
        "A visit cannot end before it starts.",
    )

    @api.model
    def _default_practitioner(self):
        return self.env['om.health.practitioner'].search(
            [('user_id', '=', self.env.uid), ('profession', 'in', ('doctor', 'dentist', 'midwife', 'therapist'))],
            limit=1,
        )

    @api.model
    def _get_my_visit_domain(self):
        """The visits that make the current user take care of the patient. Other apps add theirs."""
        uid = self.env.uid
        domain = Domain('practitioner_id', 'any!', [('user_id', '=', uid)]) | Domain(
            'team_ids', 'any!', [('user_id', '=', uid)]
        )
        locations = self.env['om.health.practitioner'].sudo().search([('user_id', '=', uid)]).location_ids
        if locations and self.env.user.has_group('om_health.group_health_nurse'):
            # a ward is looked after while the patient is there, not for ever
            domain |= Domain('location_id', 'child_of', locations.ids) & Domain('state', 'in', OPEN_STATES)
        return Domain('state', '!=', 'cancelled') & domain

    @api.model
    def _search_in_my_care(self, operator, value):
        if operator != 'in':
            return NotImplemented
        # who takes care of a patient sees all their visits, also those of colleagues
        return Domain('patient_id', 'any!', self.env['om.health.patient']._get_my_care_domain())

    @api.depends('patient_id')
    @api.depends_context('uid', 'allowed_company_ids')
    def _compute_in_my_care(self):
        for encounter in self:
            encounter.in_my_care = encounter.sudo().patient_id.in_my_care

    @api.constrains('patient_id')
    def _check_patient(self):
        if any(encounter.patient_id.merged_into_id for encounter in self):
            raise ValidationError(self.env._("This file was merged into another one. Use that one."))

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get('name', "New") == "New":
                company_id = vals.get('company_id') or self.env.company.id
                vals['name'] = (
                    self.env['ir.sequence'].sudo().with_company(company_id).next_by_code('om.health.encounter')
                )
        return super().create(vals_list)

    @api.ondelete(at_uninstall=False)
    def _unlink_only_planned(self):
        if any(encounter.state not in ('planned', 'cancelled') or encounter.date_arrival for encounter in self):
            raise UserError(self.env._("A visit that took place cannot be deleted."))

    # ------------------------------------------------------------------
    # Steps of a visit
    # ------------------------------------------------------------------

    def _check_step(self, *states):
        if any(encounter.state not in states for encounter in self):
            raise UserError(self.env._("The status of the visit changed in the meantime. Please refresh the page."))

    def action_arrive(self):
        self._check_step('planned')
        self.write({'state': 'arrived', 'date_arrival': fields.Datetime.now()})

    def action_start(self):
        self._check_step('planned', 'arrived')
        now = fields.Datetime.now()
        for encounter in self:
            encounter.write(
                {'state': 'in_progress', 'date_start': now, 'date_arrival': encounter.date_arrival or now}
            )

    def action_finish(self):
        self._check_step('in_progress')
        self.write({'state': 'finished', 'date_end': fields.Datetime.now()})

    def action_cancel(self):
        self._check_step('planned', 'arrived')
        self.write({'state': 'cancelled'})

    def action_plan_again(self):
        self._check_step('cancelled')
        self.write({'state': 'planned', 'date_arrival': False})
