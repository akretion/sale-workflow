# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import api, models


class AutomaticWorkflowJob(models.Model):
    _inherit = "automatic.workflow.job"

    @api.model
    def _create_invoices(self, create_filter):
        # Extend the domain here rather than overriding the domain of the
        # "create invoice" filter record, so that other modules extending
        # the same filter do not overwrite each other.
        return super()._create_invoices(
            create_filter + [("no_reinvoicing", "=", False)]
        )
