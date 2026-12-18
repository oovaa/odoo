from odoo import api
from odoo.fields import (
    Boolean,
    Char,
    Float,
    Integer,
    Many2many,
    Many2one,
    One2many,
    Selection,
)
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
    enrollment_ids = One2many(
        "school.enrollment",
        "student_id",
        string="Courses",
    )

    @api.onchange("name")
    def on_change_name(self):
        print("name changed to:", self.name)

    @api.depends("friends_ids")
    def _compute_friends(self):
        for student in self:
            student.friends_count = len(student.friends_ids)


class Course(Model):
    _name = "school.course"
    _description = "Course"

    name = Char(string="Course")
    code = Char(string="Code")
    credits = Integer(string="Credits")
    enrollment_ids = One2many(
        "school.enrollment",
        "course_id",
        string="Enrollments",
    )


class Enrollment(Model):
    _name = "school.enrollment"
    _description = "Enrollment"

    student_id = Many2one(
        "school.student", string="Student", required=True, ondelete="cascade"
    )
    course_id = Many2one("school.course", string="Course", required=True)
    grade = Float(string="Grade")
