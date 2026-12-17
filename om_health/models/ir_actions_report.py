from odoo import models


class IrActionsReport(models.Model):
    _inherit = 'ir.actions.report'

    def _get_rendering_context(self, report, docids, data):
        result = super()._get_rendering_context(report, docids, data)
        if docids and report.model and hasattr(self.env.get(report.model), '_health_log'):
            self.env[report.model].browse(docids)._health_log('print', note=report.name)
        return result
