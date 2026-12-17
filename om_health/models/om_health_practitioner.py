from odoo import api, fields, models


class OmHealthPractitioner(models.Model):
    _name = 'om.health.practitioner'
    _description = "Practitioner"
    _inherits = {'res.partner': 'partner_id'}
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'name'

    partner_id = fields.Many2one('res.partner', string="Contact", required=True, index=True, ondelete='restrict')
    user_id = fields.Many2one(
        'res.users',
        string="User",
        index='btree_not_null',
        ondelete='restrict',
        domain=[('share', '=', False)],
        help="The login of the practitioner. Their patients are found with it.",
    )
    profession = fields.Selection(
        [
            ('doctor', "Doctor"),
            ('dentist', "Dentist"),
            ('nurse', "Nurse"),
            ('midwife', "Midwife"),
            ('therapist', "Therapist"),
            ('pharmacist', "Pharmacist"),
            ('technician', "Technician"),
            ('other', "Other"),
        ],
        required=True,
        default='doctor',
    )
    specialty_ids = fields.Many2many('om.health.specialty', string="Specialties")
    license_number = fields.Char(copy=False)
    license_expiry = fields.Date(copy=False)
    is_license_expired = fields.Boolean(compute='_compute_is_license_expired')
    location_ids = fields.Many2many(
        'om.health.location',
        string="Places",
        help="Where this person works. Nurses see the open visits of these places.",
    )
    company_id = fields.Many2one('res.company', index=True, default=lambda self: self.env.company)
    active = fields.Boolean(default=True)

    _partner_unique = models.Constraint('UNIQUE (partner_id)', "This contact is already a practitioner.")
    _user_unique = models.Constraint('UNIQUE (user_id)', "This user is already a practitioner.")

    @api.depends('license_expiry')
    def _compute_is_license_expired(self):
        today = fields.Date.context_today(self)
        for practitioner in self:
            practitioner.is_license_expired = bool(
                practitioner.license_expiry and practitioner.license_expiry < today
            )

    @api.model_create_multi
    def create(self, vals_list):
        # the contact of a user is the one of the practitioner, not a second contact
        users = self.env['res.users'].browse(vals['user_id'] for vals in vals_list if vals.get('user_id'))
        partners = {user.id: user.partner_id.id for user in users.sudo()}
        vals_list = [
            {**vals, 'partner_id': partners[vals['user_id']]}
            if vals.get('user_id') and not vals.get('partner_id')
            else vals
            for vals in vals_list
        ]
        return super().create(vals_list)

    @api.onchange('user_id')
    def _onchange_user_id(self):
        if self.user_id and not self.name:
            self.name = self.user_id.name
