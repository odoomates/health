from odoo.exceptions import AccessError, UserError
from odoo.tests import tagged
from odoo.tools import mute_logger

from .common import HealthCommon


@tagged('post_install', '-at_install')
class TestAccessLog(HealthCommon):

    def test_opening_a_form_is_logged_once(self):
        for _i in range(2):
            self._as(self.doctor, self.patient).web_read({'name': {}, 'blood_group': {}})
        log = self._logs(self.patient)
        self.assertEqual(log.user_id, self.doctor)
        self.assertEqual((len(log), log.res_model, log.res_id), (1, 'om.health.patient', self.patient.id))

    def test_a_visit_is_logged_on_its_patient(self):
        self._as(self.doctor, self.visit).web_read({'reason': {}})
        self.assertEqual(self._logs(self.patient).res_model, 'om.health.encounter')

    def test_a_list_of_names_is_not_an_opening(self):
        Patient = self.env['om.health.patient'].with_user(self.reception)
        Patient.web_search_read([], {'name': {}, 'birth_date': {}, 'record_number': {}})
        self.assertFalse(self._logs(self.patient))

    def test_a_list_with_clinical_data_is_logged(self):
        self.env['om.health.patient'].with_user(self.doctor).web_search_read([], {'name': {}, 'blood_group': {}})
        self.assertTrue(self._logs(self.patient))
        self.assertFalse(self._logs(self.other_patient))

    def test_other_programs(self):
        self._as(self.doctor, self.patient).read(['blood_group'])
        self.assertTrue(self._logs(self.patient))
        self.env['om.health.patient'].with_user(self.other_doctor).search_read([], ['blood_group'])
        self.assertTrue(self._logs(self.other_patient))
        # all the fields, when none is named
        self.env['om.health.encounter'].with_user(self.other_doctor).search_read([('id', '=', self.other_visit.id)])
        self.assertIn('om.health.encounter', self._logs(self.other_patient).mapped('res_model'))

    def test_export(self):
        self.doctor.group_ids |= self.env.ref('base.group_allow_export')
        self._as(self.doctor, self.patient).export_data(['name', 'birth_date'])
        self.assertEqual(self._logs(self.patient, 'export').note, 'name, birth_date')

    def test_print(self):
        self.env['ir.ui.view'].create(
            {'type': 'qweb', 'name': "test_health", 'key': 'om_health.test_report', 'arch': '<t t-name="x"><p/></t>'}
        )
        report = self.env['ir.actions.report'].create(
            {'name': "Card", 'model': 'om.health.patient', 'report_name': 'om_health.test_report'}
        )
        self.env['ir.actions.report'].with_user(self.doctor)._render_qweb_html(report, self.patient.ids)
        self.assertEqual(self._logs(self.patient, 'print').note, "Card")

    @mute_logger('odoo.addons.base.models.ir_access', 'odoo.models')
    def test_nobody_changes_the_log(self):
        self._as(self.doctor, self.patient).web_read({'blood_group': {}})
        log = self._logs(self.patient)
        with self.assertRaises(UserError):
            log.sudo().write({'note': "x"})
        with self.assertRaises(UserError):
            log.sudo().unlink()
        with self.assertRaises(AccessError):
            log.with_user(self.manager).create({'user_id': 1, 'patient_id': self.patient.id, 'kind': 'open'})
        self.assertTrue(log.with_user(self.manager).read(['kind']))
