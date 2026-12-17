from odoo.exceptions import AccessError
from odoo.tests import tagged
from odoo.tools import mute_logger

from .common import HealthCommon


@tagged('post_install', '-at_install')
class TestRoles(HealthCommon):

    def test_who_sees_which_patient(self):
        both = self.patient | self.other_patient
        for user, expected in (
            (self.reception, both),
            (self.billing, both),
            (self.manager, both),
            (self.doctor, self.patient),
            (self.other_doctor, self.other_patient),
            (self.nurse, self.env['om.health.patient']),
        ):
            with self.subTest(user=user.login):
                self.assertEqual(self._seen(user, 'om.health.patient'), expected)
                self.assertEqual(self._seen(user, 'om.health.encounter').patient_id, expected)

    @mute_logger('odoo.addons.base.models.ir_access', 'odoo.models')
    def test_a_file_of_a_colleague_cannot_be_opened(self):
        with self.assertRaises(AccessError):
            self._as(self.doctor, self.other_patient).web_read({'name': {}, 'blood_group': {}})
        with self.assertRaises(AccessError):
            self._as(self.doctor, self.other_visit).write({'reason': "x"})
        self.assertFalse(self._logs(self.other_patient))

    @mute_logger('odoo.addons.base.models.ir_access', 'odoo.models')
    def test_clinical_data_is_for_the_care_roles(self):
        self.assertEqual(self._as(self.doctor, self.patient).blood_group, 'a+')
        self.assertEqual(self._as(self.doctor, self.visit).reason, "Headache")
        for user in (self.reception, self.billing, self.manager):
            with self.subTest(user=user.login):
                with self.assertRaises(AccessError):
                    self._as(user, self.patient).read(['blood_group'])
                with self.assertRaises(AccessError):
                    self._as(user, self.visit).read(['reason'])
                with self.assertRaises(AccessError):
                    self.env['om.health.patient'].with_user(user).search([('blood_group', '=', 'a+')])

    @mute_logger('odoo.addons.base.models.ir_access', 'odoo.models')
    def test_other_employees_see_nothing(self):
        for model in ('om.health.patient', 'om.health.encounter', 'om.health.identifier', 'om.health.access.log'):
            with self.subTest(model=model), self.assertRaises(AccessError):
                self.env[model].with_user(self.employee).search([])

    def test_nurse_sees_the_open_visits_of_the_ward(self):
        self.other_visit.location_id = self.bed
        self.assertEqual(self._seen(self.nurse, 'om.health.patient'), self.other_patient)
        self.other_visit.action_start()
        self.other_visit.action_finish()
        self.assertFalse(self._seen(self.nurse, 'om.health.patient'))

    def test_care_team(self):
        self.other_visit.team_ids = self.doctor_card
        self.assertEqual(self._seen(self.doctor, 'om.health.patient'), self.patient | self.other_patient)
        self.other_visit.action_cancel()
        self.assertEqual(self._seen(self.doctor, 'om.health.patient'), self.patient)

    def test_a_small_practice_sees_all(self):
        self.env.company.health_care_scope = 'all'
        self.assertEqual(self._seen(self.doctor, 'om.health.patient'), self.patient | self.other_patient)

    def test_roles_can_work(self):
        patient = self.env['om.health.patient'].with_user(self.reception).create({'name': "New Patient"})
        visit = self.env['om.health.encounter'].with_user(self.reception).create(
            {'patient_id': patient.id, 'practitioner_id': self.doctor_card.id}
        )
        visit.action_arrive()
        visit = self._as(self.doctor, visit)
        visit.action_start()
        visit.reason = "Fever"
        visit.action_finish()
        self.assertEqual(visit.state, 'finished')
        own = self.env['om.health.patient'].with_user(self.doctor).create({'name': "Walk-in"})
        self.assertTrue(own.in_my_care)

    @mute_logger('odoo.addons.base.models.ir_access', 'odoo.models')
    def test_companies(self):
        company = self.env['res.company'].create({'name': "Other Clinic"})
        self.other_patient.company_id = company
        self.assertEqual(self._seen(self.reception, 'om.health.patient'), self.patient)
        with self.assertRaises(AccessError):
            self._as(self.reception, self.other_patient).read(['name'])
