from odoo import models, fields

class HrApplicantEmployment(models.Model):
    _name = "hr.applicant.employment"
    _description = "Applicant Employment History"

    applicant_id = fields.Many2one(
        'hr.applicant', string="Applicant", required=True, ondelete='cascade'
    )
    company_name      = fields.Char(string="Company Name", required=True)
    job_title         = fields.Char(string="Job Title", required=True)
    
    salary            = fields.Float(string="Salary", required=False)
    work_city        = fields.Char(string="Work City", required=True)
    work_country     = fields.Many2one('res.country', string="Work Country", required=True)

    work_country_1   = fields.Char(string="Work Country text")

    start_date        = fields.Date(string="From Date", required=True)
    end_date          = fields.Date(string="To Date" , required=True)
    
    
    responsibilities  = fields.Text(string="Key Responsibilities")
    reason_for_leaving = fields.Text(string="Reason for Leaving")
