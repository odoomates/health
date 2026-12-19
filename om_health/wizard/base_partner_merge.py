from odoo import models
from odoo.exceptions import UserError


class BasePartnerMergeAutomaticWizard(models.TransientModel):
    _inherit = 'base.partner.merge.automatic.wizard'

    def _merge(self, partner_ids, dst_partner=None, extra_checks=True):
        """Merging the contacts of two patients would delete one of the files: Odoo drops the records that
        cannot be linked to the remaining contact. The files are merged first, by a health manager."""
        patients = self.env['om.health.patient'].sudo().with_context(active_test=False).search_count(
            [('partner_id', 'in', partner_ids)], limit=2
        )
        if patients > 1:
            # the message does not say that they are patients
            raise UserError(self.env._("These contacts cannot be merged here. Please ask your administrator."))
        return super()._merge(partner_ids, dst_partner=dst_partner, extra_checks=extra_checks)
