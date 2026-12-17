from dateutil.relativedelta import relativedelta

from odoo import api, fields, models
from odoo.exceptions import UserError, ValidationError
from odoo.fields import Domain


class OmHealthPatient(models.Model):
    """A patient. Who they are and how to reach them is on their contact; nothing on the contact tells
    that this person is a patient."""
    _name = 'om.health.patient'
    _description = "Patient"
    _inherits = {'res.partner': 'partner_id'}
    _inherit = ['om.health.audit.mixin', 'mail.thread', 'mail.activity.mixin']
    _order = 'name, id'
    _rec_names_search = ['name', 'record_number', 'phone']

    _health_identity_fields = frozenset(
        {
            'id', 'display_name', 'create_date', 'write_date', 'active', 'name', 'record_number', 'birth_date',
            'is_birth_date_estimated', 'age', 'sex', 'phone', 'email', 'company_id', 'is_unidentified',
            'is_deceased', 'activity_ids', 'activity_state', 'activity_exception_decoration',
            'activity_exception_icon', 'message_needaction', 'my_activity_date_deadline',
        }
    )

    partner_id = fields.Many2one('res.partner', string="Contact", required=True, index=True, ondelete='restrict')
    record_number = fields.Char(string="Record Number", required=True, readonly=True, copy=False, default="New")
    birth_date = fields.Date(tracking=True)
    is_birth_date_estimated = fields.Boolean(string="Estimated")
    age = fields.Char(compute='_compute_age')
    sex = fields.Selection(
        [
            ('female', "Female"),
            ('male', "Male"),
            ('indeterminate', "Indeterminate"),
            ('unknown', "Unknown"),
        ],
        string="Sex at Birth",
        tracking=True,
    )
    gender_identity = fields.Char(groups='om_health.group_health_clinical')
    blood_group = fields.Selection(
        [
            ('o-', "O-"),
            ('o+', "O+"),
            ('a-', "A-"),
            ('a+', "A+"),
            ('b-', "B-"),
            ('b+', "B+"),
            ('ab-', "AB-"),
            ('ab+', "AB+"),
        ],
        groups='om_health.group_health_clinical',
        tracking=True,
    )
    is_unidentified = fields.Boolean(
        string="Not Identified", help="A patient who arrived without a known identity.", tracking=True
    )
    death_date = fields.Date(tracking=True)
    is_deceased = fields.Boolean(compute='_compute_is_deceased', store=True)
    identifier_ids = fields.One2many('om.health.identifier', 'patient_id', string="Identifiers")
    contact_ids = fields.One2many('om.health.patient.contact', 'patient_id', string="Guardians and Emergency Contacts")
    practitioner_id = fields.Many2one(
        'om.health.practitioner', string="Usual Practitioner", index=True, ondelete='restrict', tracking=True
    )
    encounter_ids = fields.One2many('om.health.encounter', 'patient_id', string="Visits")
    encounter_count = fields.Integer(compute='_compute_encounter_count')
    emergency_access_ids = fields.One2many('om.health.emergency.access', 'patient_id')
    merged_into_id = fields.Many2one(
        'om.health.patient', readonly=True, copy=False, index='btree_not_null', ondelete='restrict'
    )
    in_my_care = fields.Boolean(
        compute='_compute_in_my_care',
        search='_search_in_my_care',
        help="The patients the current user takes care of.",
    )
    company_id = fields.Many2one(
        'res.company', index=True, help="Empty: the file is shared by all the companies."
    )
    active = fields.Boolean(default=True)

    _record_number_unique = models.Constraint('UNIQUE (record_number)', "The record number must be unique.")
    _partner_unique = models.Constraint('UNIQUE (partner_id)', "This contact already has a patient file.")

    # ------------------------------------------------------------------
    # Computes
    # ------------------------------------------------------------------

    def _health_get_patient(self):
        return self

    @api.depends('name', 'record_number')
    def _compute_display_name(self):
        for patient in self:
            patient.display_name = f'{patient.name or ""} [{patient.record_number}]'

    @api.depends('birth_date', 'death_date')
    @api.depends_context('lang', 'tz')
    def _compute_age(self):
        today = fields.Date.context_today(self)
        for patient in self:
            if not patient.birth_date:
                patient.age = False
                continue
            age = relativedelta(patient.death_date or today, patient.birth_date)
            # the age of a child is told in months, then in days
            if age.years >= 2:
                patient.age = self.env._("%s years", age.years)
            elif months := age.years * 12 + age.months:
                patient.age = self.env._("%s months", months)
            else:
                patient.age = self.env._("%s days", max(age.days, 0))

    @api.depends('death_date')
    def _compute_is_deceased(self):
        for patient in self:
            patient.is_deceased = bool(patient.death_date)

    def _compute_encounter_count(self):
        counts = dict(self.env['om.health.encounter']._read_group(
            [('patient_id', 'in', self.ids)], ['patient_id'], ['__count']
        ))
        for patient in self:
            patient.encounter_count = counts.get(patient._origin, 0)

    @api.constrains('birth_date', 'death_date')
    def _check_dates(self):
        # tomorrow, for the users whose day already started
        latest = fields.Date.today() + relativedelta(days=1)
        for patient in self:
            if patient.birth_date and patient.birth_date > latest:
                raise ValidationError(self.env._("The date of birth is in the future."))
            if patient.death_date and patient.birth_date and patient.death_date < patient.birth_date:
                raise ValidationError(self.env._("The date of death is before the date of birth."))

    # ------------------------------------------------------------------
    # Who takes care of the patient
    # ------------------------------------------------------------------

    @api.model
    def _get_my_care_domain(self):
        """The patients the current user takes care of. Other apps add theirs."""
        if self.env.company.sudo().health_care_scope == 'all':
            return Domain.TRUE
        uid = self.env.uid
        # `any!`: these conditions are what gives the access, they cannot depend on it
        return (
            Domain('create_uid', '=', uid)
            | Domain('practitioner_id', 'any!', [('user_id', '=', uid)])
            | Domain('encounter_ids', 'any!', self.env['om.health.encounter']._get_my_visit_domain())
            | Domain(
                'emergency_access_ids', 'any!', [('user_id', '=', uid), ('date_end', '>', fields.Datetime.now())]
            )
        )

    @api.model
    def _search_in_my_care(self, operator, value):
        if operator != 'in':
            return NotImplemented
        return self._get_my_care_domain()

    @api.depends_context('uid', 'allowed_company_ids')
    def _compute_in_my_care(self):
        mine = self._origin.sudo().with_context(active_test=False).search(
            Domain('id', 'in', self._origin.ids) & self._get_my_care_domain()
        )
        for patient in self:
            patient.in_my_care = not patient._origin or patient._origin.id in mine._ids

    # ------------------------------------------------------------------
    # CRUD
    # ------------------------------------------------------------------

    @api.model_create_multi
    def create(self, vals_list):
        sequence = self.env['ir.sequence'].sudo()
        for vals in vals_list:
            if vals.get('record_number', "New") == "New":
                vals['record_number'] = sequence.next_by_code('om.health.patient')
            if vals.get('is_unidentified') and not vals.get('name') and not vals.get('partner_id'):
                vals['name'] = self.env._("Unknown %s", vals['record_number'])
        return super().create(vals_list)

    def copy(self, default=None):
        raise UserError(self.env._("A patient file cannot be duplicated."))

    @api.ondelete(at_uninstall=False)
    def _unlink_never(self):
        raise UserError(self.env._("A patient file cannot be deleted. Archive it, or merge it into the right one."))

    # ------------------------------------------------------------------
    # Merge
    # ------------------------------------------------------------------

    def _merge_into(self, destination):
        """Move all that belongs to these files to ``destination`` and archive them.

        The files stay, with their access log and their number: paper and other systems may know them.
        """
        self.env['om.health.patient'].check_access('write')
        sources = self - destination
        if not sources:
            raise UserError(self.env._("Choose two different files."))
        if destination.merged_into_id or sources.merged_into_id:
            raise UserError(self.env._("One of these files is already merged into another one."))
        sources_sudo, destination_sudo = sources.sudo(), destination.sudo()
        # archived first: an identifier is moved from a file that does not count any more
        sources_sudo.write({'active': False, 'merged_into_id': destination.id})
        for model_name, field_name in self._get_merge_fields():
            records = self.env[model_name].sudo().with_context(active_test=False).search(
                [(field_name, 'in', sources.ids)]
            )
            records.write({field_name: destination.id})
        for fname in ('birth_date', 'sex', 'gender_identity', 'blood_group', 'practitioner_id', 'death_date'):
            if not destination_sudo[fname] and (source := sources_sudo.filtered(fname)[:1]):
                destination_sudo[fname] = source[fname]
        Log = self.env['om.health.access.log']
        Log._log({source: source for source in sources}, 'merge', self.env._("Into %s", destination.record_number))
        Log._log(
            {destination: destination}, 'merge', self.env._("From %s", ', '.join(sources.mapped('record_number')))
        )
        destination_sudo.message_post(
            body=self.env._("The files %s were merged into this one.", ', '.join(sources.mapped('record_number')))
        )

    @api.model
    def _get_merge_fields(self):
        """``(model, field)`` of the records that follow a patient when two files are merged."""
        kept = {'om.health.access.log', 'om.health.emergency.access', 'om.health.patient'}
        return [
            (model_name, field.name)
            for model_name, model in self.env.items()
            if not model._abstract and not model._transient and model._auto and model_name not in kept
            for field in model._fields.values()
            if field.type == 'many2one' and field.store and not field.related and field.comodel_name == self._name
        ]

    # ------------------------------------------------------------------
    # Actions
    # ------------------------------------------------------------------

    def action_open_encounters(self):
        self.ensure_one()
        action = self.env['ir.actions.act_window']._for_xml_id('om_health.om_health_encounter_action')
        action.update(
            domain=[('patient_id', '=', self.id)],
            context={'default_patient_id': self.id, 'default_practitioner_id': self.practitioner_id.id},
        )
        return action


class OmHealthPatientContact(models.Model):
    _name = 'om.health.patient.contact'
    _description = "Guardian or Emergency Contact"
    _inherit = ['om.health.audit.mixin']
    _order = 'is_guardian desc, id'
    _rec_name = 'partner_id'

    patient_id = fields.Many2one('om.health.patient', required=True, index=True, ondelete='cascade')
    partner_id = fields.Many2one('res.partner', string="Contact", required=True, index=True, ondelete='restrict')
    phone = fields.Char(related='partner_id.phone')
    relation = fields.Selection(
        [
            ('parent', "Parent"),
            ('partner', "Husband, Wife or Partner"),
            ('child', "Child"),
            ('sibling', "Brother or Sister"),
            ('relative', "Other Relative"),
            ('friend', "Friend"),
            ('other', "Other"),
        ],
        required=True,
        default='parent',
    )
    is_guardian = fields.Boolean(string="Guardian", help="Decides for the patient: a minor, or an adult under care.")
    is_emergency = fields.Boolean(string="Call in an Emergency", default=True)

    @api.constrains('patient_id', 'partner_id')
    def _check_not_self(self):
        if any(contact.partner_id == contact.patient_id.partner_id for contact in self):
            raise ValidationError(self.env._("A patient cannot be their own guardian or emergency contact."))
