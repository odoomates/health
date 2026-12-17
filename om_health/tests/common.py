from odoo.tests import TransactionCase, new_test_user


class HealthCommon(TransactionCase):
    """One user per role, two practitioners, and a patient of each."""

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.env.company.health_care_scope = 'team'
        cls.reception = cls._user('reception')
        cls.nurse = cls._user('nurse')
        cls.doctor = cls._user('practitioner', 'health_doctor')
        cls.other_doctor = cls._user('practitioner', 'health_other_doctor')
        cls.billing = cls._user('billing')
        cls.manager = cls._user('manager')
        cls.employee = new_test_user(cls.env, login='health_employee', groups='base.group_user')

        Location = cls.env['om.health.location']
        cls.ward = Location.create({'name': "Ward", 'kind': 'ward'})
        cls.bed = Location.create({'name': "Bed 1", 'kind': 'bed', 'parent_id': cls.ward.id})

        Practitioner = cls.env['om.health.practitioner']
        cls.doctor_card = Practitioner.create({'user_id': cls.doctor.id})
        cls.other_doctor_card = Practitioner.create({'user_id': cls.other_doctor.id})
        cls.nurse_card = Practitioner.create(
            {'user_id': cls.nurse.id, 'profession': 'nurse', 'location_ids': cls.ward.ids}
        )

        Patient = cls.env['om.health.patient']
        cls.patient = Patient.create({'name': "Ada Test", 'birth_date': '1990-02-01', 'blood_group': 'a+'})
        cls.other_patient = Patient.create({'name': "Ben Test", 'birth_date': '1980-03-04', 'blood_group': 'o-'})
        Encounter = cls.env['om.health.encounter']
        cls.visit = Encounter.create(
            {'patient_id': cls.patient.id, 'practitioner_id': cls.doctor_card.id, 'reason': "Headache"}
        )
        cls.other_visit = Encounter.create(
            {'patient_id': cls.other_patient.id, 'practitioner_id': cls.other_doctor_card.id, 'reason': "Back pain"}
        )
        cls.env.flush_all()

    @classmethod
    def _user(cls, role, login=None):
        return new_test_user(cls.env, login=login or f'health_{role}', groups=f'om_health.group_health_{role}')

    def _as(self, user, record):
        """The record as this user reads it, with nothing left in the cache."""
        self.env.flush_all()
        self.env.invalidate_all()
        return record.with_env(self.env(user=user, su=False))

    def _seen(self, user, model):
        records = self.env[model].with_env(self.env(user=user, su=False)).search(
            [('id', 'in', (self.patient | self.other_patient).ids)]
            if model == 'om.health.patient'
            else [('patient_id', 'in', (self.patient | self.other_patient).ids)]
        )
        return records.with_env(self.env)

    def _logs(self, patient, kind='open'):
        return self.env['om.health.access.log'].search([('patient_id', '=', patient.id), ('kind', '=', kind)])
