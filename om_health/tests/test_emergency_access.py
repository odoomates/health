from datetime import timedelta

from odoo import fields
from odoo.exceptions import AccessError, UserError
from odoo.tests import tagged
from odoo.tools import mute_logger

from .common import HealthCommon


@tagged('post_install', '-at_install')
class TestEmergencyAccess(HealthCommon):

    def _open(self, user=None, **values):
        values.setdefault('reason', "Unconscious in the waiting room")
        return self.env['om.health.emergency.access.wizard'].with_user(user or self.doctor).create(values).action_open()

    def test_open_until_it_ends(self):
        action = self._open(number=self.other_patient.record_number)
        self.assertEqual(action['res_id'], self.other_patient.id)
        self.assertEqual(self._as(self.doctor, self.other_patient).blood_group, 'o-')
        self.assertEqual(self._as(self.doctor, self.other_visit).reason, "Back pain")
        self.assertEqual(self._logs(self.other_patient, 'emergency').note, "Unconscious in the waiting room")

        access = self.env['om.health.emergency.access'].search([('patient_id', '=', self.other_patient.id)])
        self.assertEqual(access.user_id, self.doctor)
        access.date_end = fields.Datetime.now() - timedelta(seconds=1)
        self.assertEqual(self._seen(self.doctor, 'om.health.patient'), self.patient)

    def test_only_for_this_user(self):
        self._open(number=self.other_patient.record_number)
        self.assertFalse(self._seen(self.nurse, 'om.health.patient'))

    def test_managers_are_told_without_the_name(self):
        self._open(number=self.other_patient.record_number)
        access = self.env['om.health.emergency.access'].search([('patient_id', '=', self.other_patient.id)])
        messages = self.env['mail.message'].search([('model', '=', access._name), ('res_id', '=', access.id)])
        self.assertIn(self.manager.partner_id, messages.notified_partner_ids)
        self.assertIn(self.other_patient.record_number, ''.join(messages.mapped('body')))
        for message in messages:
            self.assertNotIn("Ben", f'{message.body}{message.subject}{message.record_name}')
        self.assertNotIn("Ben", access.display_name)

    def test_finding_the_patient(self):
        self.env['om.health.identifier'].create(
            {
                'patient_id': self.other_patient.id,
                'type_id': self.env.ref('om_health.identifier_type_passport').id,
                'value': "X123",
            }
        )
        self.assertEqual(self._open(number="X123")['res_id'], self.other_patient.id)
        self.assertEqual(self._open(name="ben test", birth_date='1980-03-04')['res_id'], self.other_patient.id)
        for values in (
            {'number': "X12"},
            {'name': "Ben%", 'birth_date': '1980-03-04'},
            {'name': "Ben Test"},
            {},
            {'number': "X123", 'reason': "now"},
        ):
            with self.subTest(values=values), self.assertRaises(UserError):
                self._open(**values)

    @mute_logger('odoo.addons.base.models.ir_access', 'odoo.models')
    def test_not_for_the_other_roles(self):
        for user in (self.reception, self.billing, self.manager):
            with self.subTest(user=user.login), self.assertRaises(AccessError):
                self._open(user, number=self.other_patient.record_number)
        with self.assertRaises(AccessError):
            self.env['om.health.emergency.access'].with_user(self.doctor).create(
                {
                    'user_id': self.doctor.id,
                    'patient_id': self.other_patient.id,
                    'reason': "x",
                    'date_end': '2099-01-01',
                    'company_id': self.env.company.id,
                }
            )
