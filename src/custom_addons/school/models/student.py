from odoo import api
from odoo.fields import Boolean, Char, Integer, Many2many, Many2one, One2many, Selection
from odoo.models import Model


class Student(Model):
    _name = "school.student"
    _description = "a student from a school"

    name = Char(string="Name")
    age = Integer(string="Age")
    year = Integer(string="Year")
    suspended = Boolean(string="Suspended")
    gender = Selection(
        [("male", "Male"), ("female", "Female"), ("super_mail", "Super Mail")],
        string="Gender",
    )
    friends_ids = Many2many(
        "school.student",
        "student_friend_relation",
        "student_id",
        "friend_id",
        string="Friends",
    )
    friends_count = Integer(
        string="Friends Count",
        compute="_compute_friends",
        store=False,
    )
    specialization_ids = One2many(
        "school.specialization",
        "student_id",
        string="Specializations",
    )

    @api.onchange("name")
    def on_change_name(self):
        print("name changed to:", self.name)

    @api.depends("friends_ids")
    def _compute_friends(self):
        for student in self:
            student.friends_count = len(student.friends_ids)


class Specialization(Model):
    _name = "school.specialization"
    _description = "Specialization"

    name = Char(string="Specialization")
    courses_count = Integer(string="Courses count")
    years = Integer(string="Years")
    student_id = Many2one("school.student", string="Student")
