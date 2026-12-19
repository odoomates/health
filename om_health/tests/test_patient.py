from dateutil.relativedelta import relativedelta

from odoo import fields
from odoo.exceptions import UserError, ValidationError
from odoo.tests import tagged

from .common import HealthCommon


@tagged('post_install', '-at_install')
class TestPatient(HealthCommon):

    def test_age(self):
        today = fields.Date.context_today(self.patient)
        for birth, expected in (
            (relativedelta(days=3), "3 days"),
            (relativedelta(months=7), "7 months"),
            (relativedelta(months=23), "23 months"),
            (relativedelta(years=40), "40 years"),
        ):
            self.patient.birth_date = today - birth
            self.assertEqual(self.patient.age, expected)
        self.patient.write({'birth_date': '1950-01-01', 'death_date': '2000-01-02'})
        self.assertEqual(self.patient.age, "50 years")
        self.assertTrue(self.patient.is_deceased)

    def test_dates(self):
        with self.assertRaises(ValidationError):
            self.patient.birth_date = fields.Date.today() + relativedelta(days=2)
        with self.assertRaises(ValidationError):
            self.patient.death_date = '1980-01-01'

    def test_unknown_patient(self):
        patient = self.env['om.health.patient'].with_user(self.reception).create({'is_unidentified': True})
        self.assertIn(patient.record_number, patient.name)

    def test_identifiers(self):
        Identifier = self.env['om.health.identifier']
        kind = self.env['om.health.identifier.type'].create({'name': "Test ID", 'pattern': '[0-9]{4}'})
        values = {'type_id': kind.id, 'patient_id': self.patient.id}
        self.assertEqual(Identifier.create({**values, 'value': " 1234 "}).value, "1234")
        for wrong in ("123", "12345", "abcd"):
            with self.subTest(value=wrong), self.assertRaises(ValidationError):
                Identifier.create({**values, 'value': wrong})
        with self.assertRaises(ValidationError) as error:
            Identifier.create({**values, 'value': "1234", 'patient_id': self.other_patient.id})
        self.assertNotIn("Ada", str(error.exception))
        with self.assertRaises(ValidationError):
            kind.pattern = '['

    def test_a_file_is_never_deleted_or_copied(self):
        with self.assertRaises(UserError):
            self.patient.unlink()
        with self.assertRaises(UserError):
            self.patient.copy()

    def test_the_contact_does_not_tell(self):
        partner = self.patient.partner_id.with_user(self.employee)
        with self.assertRaises(UserError) as error:
            self.patient.partner_id.unlink()
        self.assertNotIn("atient", str(error.exception))
        values = partner.read()[0]
        self.assertFalse([name for name in values if 'health' in name or 'patient' in name])
        self.assertNotIn("atient", ''.join(partner.sudo().message_ids.mapped(lambda m: f'{m.body}{m.subject}')))

    def test_archive_keeps_the_contact(self):
        self.patient.active = False
        self.assertTrue(self.patient.partner_id.active)
