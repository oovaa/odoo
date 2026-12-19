from odoo.fields import Char, Many2one
from odoo.models import Model


# delegation inheritance: Instructor IS a res.partner with extra fields
class Instructor(Model):
    _name = "school.instructor"
    _inherit = ["school.audit.mixin"]
    _description = "Instructor"
    _inherits = {"res.partner": "partner_id"}

    partner_id = Many2one(
        "res.partner",
        required=True,
        ondelete="cascade",
    )  # behavis like  one2one
    subject = Char(string="Subject")
