from odoo.fields import Char
from odoo.models import AbstractModel


class AuditMixin(AbstractModel):
    _name = "school.audit.mixin"
    _description = "Audit Mixin"

    created_note = Char(string="Created Note")

    def log_note(self, message):
        print(f"[audit] {self._name}: {message}")


# abstract mixin: no table; fields and methods mixed into other models
