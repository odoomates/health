from odoo.exceptions import AccessError, UserError, ValidationError
from odoo.tests import tagged
from odoo.tools import mute_logger

from .common import HealthCommon


@tagged('post_install', '-at_install')
class TestPatientMerge(HealthCommon):

    def _merge(self, user=None):
        return self.env['om.health.patient.merge.wizard'].with_user(user or self.manager).create(
            {'patient_id': self.patient.id, 'source_id': self.other_patient.id}
        ).action_merge()

    def test_merge_files(self):
        self.patient.blood_group = False
        identifier = self.env['om.health.identifier'].create(
            {
                'patient_id': self.other_patient.id,
                'type_id': self.env.ref('om_health.identifier_type_national_id').id,
                'value': "42",
            }
        )
        self._as(self.other_doctor, self.other_patient).web_read({'blood_group': {}})
        self._merge()
        self.assertEqual(self.other_visit.patient_id, self.patient)
        self.assertEqual(identifier.patient_id, self.patient)
        self.assertEqual(self.patient.blood_group, 'o-')
        self.assertEqual(str(self.patient.birth_date), '1990-02-01')
        # the duplicate stays, with its log
        self.assertFalse(self.other_patient.active)
        self.assertEqual(self.other_patient.merged_into_id, self.patient)
        self.assertTrue(self._logs(self.other_patient))
        self.assertEqual(self._logs(self.patient, 'merge').user_id, self.manager)
        self.assertEqual(self._seen(self.other_doctor, 'om.health.patient'), self.patient)
        with self.assertRaises(UserError):
            self._merge()
        with self.assertRaises(ValidationError):
            self.env['om.health.encounter'].create({'patient_id': self.other_patient.id})

    @mute_logger('odoo.addons.base.models.ir_access', 'odoo.models')
    def test_only_a_manager_merges(self):
        with self.assertRaises(AccessError):
            self._merge(self.doctor)

    def test_merging_contacts_never_deletes_a_file(self):
        wizard = self.env['base.partner.merge.automatic.wizard']
        partners = self.patient.partner_id | self.other_patient.partner_id
        with self.assertRaises(UserError) as error:
            wizard._merge(partners.ids, self.patient.partner_id)
        self.assertNotIn("atient", str(error.exception))
        # one patient and another contact: the file follows the contact
        contact = self.env['res.partner'].create({'name': "Ada T."})
        wizard._merge((self.patient.partner_id | contact).ids, contact)
        self.patient.invalidate_recordset()
        self.assertEqual(self.patient.partner_id, contact)
