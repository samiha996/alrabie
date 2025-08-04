from odoo import models, fields

class HrApplicantEducation(models.Model):
    _name = "hr.applicant.education"
    _description = "Applicant Education Record"

    applicant_id = fields.Many2one(
        'hr.applicant', 
        string="Applicant", 
        ondelete='cascade', 
        required=True,
    )
    level = fields.Selection([
        ('high_school', "High School"),
        ('bachelor',    "Bachelor’s"),
        ('master',      "Master’s"),
        ('phd',         "PhD"),
        ('other',       "Other"),
    ], string="Level of Education", required=True)
    institution = fields.Char(string="Name of Institution", required=True)
    field_of_study = fields.Char(string="Major / Field of Study", required=True)
    graduation_year = fields.Integer(string="Year of Graduation")
    certifications = fields.Text(
        string="Certifications or Licenses", 
        help="List any relevant certifications or licenses"
    )
