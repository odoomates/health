from dateutil.relativedelta import relativedelta

from odoo import fields
from odoo.exceptions import AccessError
from odoo.addons.om_health.tests.common import HealthCommon


class TestRetention(HealthCommon):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.Rule = cls.env['om.health.retention.rule']
        cls.Review = cls.env['om.health.retention.review']
        # no rule of another module or of the demo data may change what these tests count
        cls.Rule.search([]).write({'active': False})
        cls.rolling_3_years = cls.Rule.create(
            {'name': "3 years from the last visit", 'date_source': 'last_visit', 'amount': 3, 'unit': 'years'}
        )

    def _finish_visit(self, patient, years_ago=0, days_ago=0, **vals):
        """A finished visit that ended this long ago."""
        ended = fields.Datetime.now() - relativedelta(years=years_ago, days=days_ago)
        return self.env['om.health.encounter'].create(
            {'patient_id': patient.id, 'state': 'finished', 'date_end': ended, **vals}
        )

    def _listed(self, patient):
        self.Review._cron_list_due_records()
        return self.Review.search([('patient_id', '=', patient.id)])

    # ------------------------------------------------------------------
    # Last visit
    # ------------------------------------------------------------------

    def test_last_visit_is_the_end_of_the_latest_finished_visit(self):
        self.assertFalse(self.patient.last_visit_date, "a planned visit is not a visit that took place")
        old = self._finish_visit(self.patient, years_ago=2)
        self.assertEqual(self.patient.last_visit_date, old.date_end)
        # a visit with another practitioner of the same company extends it
        recent = self._finish_visit(self.patient, days_ago=1, practitioner_id=self.other_doctor_card.id)
        self.assertEqual(self.patient.last_visit_date, recent.date_end)
        # a visit that is not finished does not
        self.env['om.health.encounter'].create(
            {'patient_id': self.patient.id, 'state': 'in_progress', 'date_end': fields.Datetime.now()}
        )
        self.assertEqual(self.patient.last_visit_date, recent.date_end)

    def test_last_visit_ignores_a_visit_of_another_company(self):
        other_company = self.env['res.company'].create({'name': "Other Hospital"})
        self.patient.company_id = self.env.company
        self._finish_visit(self.patient, days_ago=1, company_id=other_company.id)
        self.assertFalse(self.patient.last_visit_date)
        mine = self._finish_visit(self.patient, years_ago=1)
        self.assertEqual(self.patient.last_visit_date, mine.date_end)

    # ------------------------------------------------------------------
    # Rules
    # ------------------------------------------------------------------

    def test_end_date_counts_from_the_last_visit(self):
        visit = self._finish_visit(self.patient, years_ago=1)
        expected = visit.date_end.date() + relativedelta(years=3)
        self.assertEqual(self.rolling_3_years._end_date(self.patient), expected)

    def test_longest_period_wins(self):
        self._finish_visit(self.patient, years_ago=1)
        longer = self.Rule.create({'name': "10 years", 'amount': 10, 'unit': 'years'})
        self.Rule.create({'name': "90 days", 'amount': 90, 'unit': 'days'})
        rule, end_date = self.Rule.search([])._longest_end(self.patient)
        self.assertEqual(rule, longer)
        self.assertEqual(end_date, self.patient.last_visit_date.date() + relativedelta(years=10))

    def test_minor_counts_from_the_day_of_becoming_an_adult(self):
        adult_rule = self.Rule.create({'name': "1 year as adult", 'date_source': 'adult', 'amount': 1})
        self.patient.birth_date = fields.Date.today() - relativedelta(years=10)
        self.assertEqual(
            adult_rule._end_date(self.patient),
            self.patient.birth_date + relativedelta(years=self.env.company.health_adult_age + 1),
        )
        self.env.company.health_adult_age = 21  # a country sets its own age
        self.assertEqual(
            adult_rule._end_date(self.patient), self.patient.birth_date + relativedelta(years=22)
        )

    def test_a_rule_without_a_date_keeps_the_file(self):
        self._finish_visit(self.patient, years_ago=5)  # the 3-year rule alone would list it
        self.assertTrue(self._listed(self.patient))
        self.Review.search([]).unlink()
        self.patient.birth_date = False
        self.Rule.create({'name': "Adult", 'date_source': 'adult', 'amount': 20})
        self.assertFalse(self._listed(self.patient), "no date for one rule: the file is not listed")

    # ------------------------------------------------------------------
    # The list to review
    # ------------------------------------------------------------------

    def test_a_file_is_listed_when_its_period_ended(self):
        self._finish_visit(self.patient, years_ago=4)
        self._finish_visit(self.other_patient, years_ago=1)
        listed = self._listed(self.patient)
        self.assertEqual(listed.rule_id, self.rolling_3_years)
        self.assertEqual(listed.end_date, self.patient.last_visit_date.date() + relativedelta(years=3))
        self.assertFalse(self._listed(self.other_patient))

    def test_no_visit_no_date_not_listed(self):
        self.assertFalse(self.patient.last_visit_date)
        self.assertFalse(self._listed(self.patient))

    def test_a_new_visit_takes_the_file_off_the_list(self):
        self._finish_visit(self.patient, years_ago=4)
        self.assertTrue(self._listed(self.patient))
        self._finish_visit(self.patient, days_ago=1)
        self.assertFalse(self._listed(self.patient))

    def test_listing_twice_makes_one_line(self):
        self._finish_visit(self.patient, years_ago=4)
        self._listed(self.patient)
        self.assertEqual(len(self._listed(self.patient)), 1)

    def test_listing_erases_nothing(self):
        self._finish_visit(self.patient, years_ago=4)
        visits = self.patient.encounter_ids
        self._listed(self.patient)
        self.assertTrue(self.patient.exists())
        self.assertTrue(self.patient.active)
        self.assertEqual(self.patient.encounter_ids, visits)

    # ------------------------------------------------------------------
    # Roles
    # ------------------------------------------------------------------

    def test_only_the_manager_reads_the_list_and_the_rules(self):
        self._finish_visit(self.patient, years_ago=4)
        self._listed(self.patient)
        for user in (self.reception, self.nurse, self.doctor, self.billing, self.employee):
            with self.subTest(user=user.login):
                with self.assertRaises(AccessError):
                    self.Review.with_user(user).search([])
                with self.assertRaises(AccessError):
                    self.Rule.with_user(user).search([])
        self.assertTrue(self.Review.with_user(self.manager).search([('patient_id', '=', self.patient.id)]))
        self.assertTrue(self.Rule.with_user(self.manager).search([('id', '=', self.rolling_3_years.id)]))

    def test_the_manager_cannot_change_the_list(self):
        self._finish_visit(self.patient, years_ago=4)
        line = self._listed(self.patient)
        with self.assertRaises(AccessError):
            line.with_user(self.manager).write({'end_date': fields.Date.today()})
        with self.assertRaises(AccessError):
            line.with_user(self.manager).unlink()
        with self.assertRaises(AccessError):
            self.Review.with_user(self.manager).create(
                {'patient_id': self.other_patient.id, 'rule_id': self.rolling_3_years.id, 'end_date': fields.Date.today()}
            )

    def test_the_manager_manages_the_rules(self):
        rule = self.Rule.with_user(self.manager).create({'name': "5 years", 'amount': 5})
        rule.write({'amount': 6})
        rule.unlink()

    def test_last_visit_is_not_for_reception_or_billing(self):
        self._finish_visit(self.patient, days_ago=1)
        for user in (self.reception, self.billing):
            with self.subTest(user=user.login):
                with self.assertRaises(AccessError):
                    self._as(user, self.patient).last_visit_date

    def test_opening_a_line_is_logged(self):
        self._finish_visit(self.patient, years_ago=4)
        line = self._listed(self.patient)
        before = len(self._logs(self.patient))
        self._as(self.manager, line).read(['end_date'])  # what a list or a form of the web client does
        self.assertEqual(len(self._logs(self.patient)), before + 1)

    def test_companies(self):
        other_company = self.env['res.company'].create({'name': "Other Hospital"})
        self.patient.company_id = other_company
        self._finish_visit(self.patient, years_ago=4, company_id=other_company.id)
        self._listed(self.patient)
        manager = self.manager.with_company(self.env.company)
        self.assertFalse(
            self.Review.with_user(manager).with_context(allowed_company_ids=self.env.company.ids).search(
                [('patient_id', '=', self.patient.id)]
            )
        )
