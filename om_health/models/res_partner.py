from odoo import api, models
from odoo.exceptions import UserError


class ResPartner(models.Model):
    _inherit = 'res.partner'

    @api.ondelete(at_uninstall=False)
    def _unlink_except_health(self):
        # without a word on why: who deletes a contact may not know that it is a patient
        if self.env['om.health.patient'].sudo().with_context(active_test=False).search_count(
            [('partner_id', 'in', self.ids)], limit=1
        ):
            raise UserError(self.env._("This contact is used by other documents. Archive it instead."))
