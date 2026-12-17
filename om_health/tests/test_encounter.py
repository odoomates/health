from odoo.exceptions import UserError
from odoo.tests import tagged

from .common import HealthCommon


@tagged('post_install', '-at_install')
class TestEncounter(HealthCommon):

    def test_steps(self):
        visit = self.visit
        visit.action_arrive()
        visit.action_start()
        visit.action_finish()
        self.assertTrue(visit.date_arrival <= visit.date_start <= visit.date_end)
        for step in ('action_arrive', 'action_start', 'action_finish', 'action_cancel', 'action_plan_again'):
            with self.subTest(step=step), self.assertRaises(UserError):
                getattr(visit, step)()

    def test_a_visit_that_took_place_stays(self):
        self.visit.action_arrive()
        self.visit.action_cancel()
        with self.assertRaises(UserError):
            self.visit.unlink()
        self.other_visit.unlink()
        self.assertFalse(self.other_visit.exists())

    def test_default_practitioner(self):
        Encounter = self.env['om.health.encounter']
        self.assertEqual(Encounter.with_user(self.doctor).new().practitioner_id, self.doctor_card)
        self.assertFalse(Encounter.with_user(self.nurse).new().practitioner_id)
