# prototype inheritance: new model copying school.student fields into its own table
from odoo.fields import Integer, Many2many
from odoo.models import Model


class Alumni(Model):
    _name = "school.alumni"
    _inherit = ["school.student", "school.audit.mixin"]
    _description = "Alumni"

    graduation_year = Integer(string="Graduation Year")
    # prototype copies friends_ids too, including its explicit relation table,
    # which collides with school.student's; give alumni its own relation
    friends_ids = Many2many(
        "school.alumni",
        "alumni_friend_relation",
        "alumni_id",
        "friend_id",
        string="Friends",
    )
