from odoo import models


class OmHealthAuditMixin(models.AbstractModel):
    """Log who opens, exports or prints the records of a model that belongs to a patient.

    All the ways of reading a record from outside go through ``web_read`` (forms, lists, cards),
    ``read`` and ``search_read`` (other programs), ``export_data`` and the reports. What the code of
    Odoo reads for itself is not logged.

    A list that only shows who the patients are is not an opening: the fields that identify a
    patient are in ``_health_identity_fields``. Any other field logs each record that is read.
    """
    _name = 'om.health.audit.mixin'
    _description = "Log of the Access to Patient Files"

    # fields that anybody who may see the list can read without a line in the log
    _health_identity_fields = frozenset({'id', 'display_name', 'create_date', 'write_date'})

    def _health_get_patient(self):
        """The patient this record belongs to."""
        return self.patient_id

    def _health_log(self, kind, field_names=None, note=False):
        if self.env.su or not self:
            return
        if field_names is not None and self._health_identity_fields.issuperset(field_names):
            return
        records = self._origin.sudo()
        self.env['om.health.access.log']._log(
            {record: record._health_get_patient() for record in records}, kind, note=note
        )

    def web_read(self, specification):
        result = super().web_read(specification)
        self._health_log('open', specification)
        return result

    def read(self, fields=None, load='_classic_read'):
        result = super().read(fields, load=load)
        self._health_log('open', fields or None)
        return result

    def search_read(self, domain=None, fields=None, offset=0, limit=None, order=None, **read_kwargs):
        result = super().search_read(domain, fields, offset=offset, limit=limit, order=order, **read_kwargs)
        self.browse(row['id'] for row in result)._health_log('open', fields or None)
        return result

    def export_data(self, fields_to_export):
        result = super().export_data(fields_to_export)
        self._health_log('export', note=', '.join(fields_to_export)[:500])
        return result
