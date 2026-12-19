# classic inheritence where you extend the existing model data and override functions
from odoo import api
from odoo.fields import Char
from odoo.models import Model


# classical inheritance: extends school.student in place (same model, same table)
class StudentExtension(Model):
    _inherit = "school.student"
    nickname = Char(string="nickname")

    @api.model_create_multi
    def create(self, vals_list):
        records = super().create(vals_list)
        for record in records:
            print("classical create() fired:", record.name, record.nickname)
        return records

    # in place alteration of the database table
