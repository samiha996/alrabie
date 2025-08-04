from odoo import models, fields, api

class HrApplicant(models.Model):
    _inherit = "hr.applicant"
    
    employment_ids = fields.One2many(
        'hr.applicant.employment', 'applicant_id', string="Employment History"
    )
    
    first_name = fields.Char(string="First Name",  store=True)

    middle_name = fields.Char(
        string="Middle Name", required=True, store=True,)

    last_name = fields.Char(
        string="Last Name", required=True , store=True)
    
    date_of_birth = fields.Date(
        string="Date of Birth", required=True, store=True,)
    
    
    nationality_1_id = fields.Many2one(
        'res.country', string="Nationality",
        help="Applicant’s primary nationality",  store=True
    )
    
    nationality_2_id = fields.Many2one(
        'res.country', string="Place of Birth",  store=True,
    )
    religion= fields.Char(
        string="Religion",  required=True, store=True
    )
    social_insurance= fields.Char(
        string="Social Insurance", required=False, store=True
    )
    
    disease = fields.Char(
        string="Disease",  required=False, store=True,
        help="If you have any chronic diseases, please specify"
    )

    civil_court= fields.Char(
        string="Civil Court", required=False, store=True
    )


    previously_worked = fields.Selection([
        ('yes', 'Yes'),
        ('no',  'No'), 
    ], string="Worked for Al Rabie?", default='no', required=True, store=True)
    
    social_status = fields.Selection([
        ('single', 'Single'),
        ('married', 'Married'),
    ], string="Social Status", default='single',required=True, store=True)
    
    gender= fields.Selection([
        ('male', 'Male'),
        ('female', 'Female'),
    ], string="Gender", default='male', required=True, store=True)
    
    address= fields.Char(
        string="Address", required=True, store=True,
    )
    area = fields.Char(
        string="Area", required=False, store=True
    )
    city = fields.Char(
        string="City", required=True, store=True
    )
    po_box = fields.Char(
        string="P.O. Box", required=False, store=True
    )
    identity_card= fields.Char(
        string="Identity Card", required=True, store=True
    )
    
    document_type = fields.Char(
        string="Document Type", required=False, store=True
    )

    place_of_issue = fields.Char(
        string="Place of Issue", required=False, store=True
    )

    issue_date = fields.Date(string="Issue Date", required=False, store=True)
    expiry_date = fields.Date(string="Expiry Date", required=False, store=True)

    name = fields.Char(string="Full Name", store=True)
    
    
    #scientific qualifications
    
    degree= fields.Char(
        string="Degree", required=True, store=True,
    )
    gpa=fields.Float(
        string="GPA", required=False, store=True,  
        help="Grade Point Average of your degree"
    )
    specialization = fields.Char(
        string="Specialization", required=True, store=True,
    )
    
    institute = fields.Char(
        string="Institute", required=False, store=True,
    )

    appreciation = fields.Char(
        string="Appreciation", required=False, store=True,
    )  
    place_of_study = fields.Char(
        string="Place of Study", required=True, store=True,
    ) 
    place_of_graduation= fields.Char(
        string="Place of Graduation", required=True, store=True,
    )
    years_spent = fields.Integer(
        string="Years Spent", required=False, store=True,
    )
    
    #training courses
    course_name = fields.Char(string="Course Name", required=True)
    training_center = fields.Char(string="Training Center")
    training_city = fields.Char(string="Training City")
    training_from_date = fields.Date(string="Training From Date", required=True)
    training_to_date = fields.Date(string="Training To Date", required=True)
    
    #english level
    reading_level = fields.Selection([
        ('basic', 'Basic'),
        ('intermediate', 'Intermediate'),
        ('advanced', 'Advanced'),
        ('fluent', 'Fluent')
    ], string="Reading")

    writing_level = fields.Selection([
        ('basic', 'Basic'),
        ('intermediate', 'Intermediate'),
        ('advanced', 'Advanced'),
        ('fluent', 'Fluent')
    ], string="Writing")

    speaking_level = fields.Selection([
        ('basic', 'Basic'),
        ('intermediate', 'Intermediate'),
        ('advanced', 'Advanced'),
        ('fluent', 'Fluent')
    ], string="Speaking")

    position_title = fields.Char(string="Position Title", required=True)
    preferred_location = fields.Char(string="Preferred Location")
    
    
    # ################################################

    # @api.onchange('first_name', 'middle_name', 'last_name')
    # def _onchange_name(self):
    #     for rec in self:
    #         parts = filter(None, [rec.first_name, rec.middle_name, rec.last_name])
    #         rec.name = ' '.join(parts)

    # @api.model
    # def create(self, vals):
    #     # Auto-generate name before creation
    #     vals['name'] = ' '.join(filter(None, [
    #         vals.get('first_name', ''),
    #         vals.get('middle_name', ''),
    #         vals.get('last_name', '')
    #     ])).strip()
    #     return super().create(vals)

    # def write(self, vals):
    #     for rec in self:
    #         first = vals.get('first_name', rec.first_name)
    #         middle = vals.get('middle_name', rec.middle_name)
    #         last = vals.get('last_name', rec.last_name)
    #         vals['name'] = ' '.join(filter(None, [first, middle, last])).strip()
    #     return super().write(vals)

    
    
    
    
    
    
    # has_second_nationality = fields.Boolean(
    #     string="Do you have a second nationality?",
    #     default=False,
    # )

    # country_residence_id = fields.Many2one(
    #     'res.country', string="Country of Residence",
    #     help="Country where the applicant currently resides"
    # )
    # city_residence = fields.Char(
    #     string="City of Residence",
    #     help="City where the applicant currently resides"
    # )
    
    # visa_type = fields.Selection([
    #     ('tourist', 'Tourist'),
    #     ('work',    'Work'),
    #     ('student', 'Student'),
    #     ('other',   'Other'),
    # ], string="Visa Type",
    #    help="Type of visa held by the applicant")

    # visa_validity = fields.Date(
    #     string="Visa Validity",
    #     help="Expiration date of the visa")
    
    
    # nationality_differs = fields.Boolean(
    #     string="Nationality ≠ Residence",
    #     compute="_compute_nationality_differs",
    #     store=True, default=False) 
    
    # hear_about = fields.Char(
    #     string="How did you hear about this position?",
    #     help="E.g. LinkedIn, Referral, Company Website…"
    # )
    
    # notice_period = fields.Selection([
    #     ('immediate', 'Immediate'),
    #     ('1_month', '1 Month'),
    #     ('2_months', '2 Months'),
    #     ('3_months', '3 Months'),
    #     ('other', 'Other'),
    # ], string="Notice Period")
    
    # current_monthly_salary = fields.Float(
    #     string="Current Monthly Salary",
    #     digits='Payroll',
    #     help="Your current gross salary per month"
    # )
    # requested_monthly_salary = fields.Float(
    #     string="Requested Monthly Salary",
    #     digits='Payroll',
    #     help="Your expected gross salary per month"
    # )
    # relocation_ok = fields.Selection(
    #     [('yes', 'Yes'), ('no', 'No')],
    #     default='no',
    #     string="Open to Relocation?",
    #     help="Are you willing to relocate for this position?"
    # )
    # education_ids = fields.One2many(
    #     'hr.applicant.education',
    #     'applicant_id',
    #     string="Education and Qualifications",
    # )
    # employment_ids = fields.One2many(
    #     'hr.applicant.employment', 'applicant_id', string="Employment History"
    # )
    
    
    
    

    # know_someone = fields.Selection([
    #     ('yes', 'Yes'),
    #     ('no',  'No'),
    # ], string="Do you know anyone working at Glassline?", default='no')

    # specify_contact = fields.Char(
    #     string="If yes, please specify",
    #     help="Name or relationship of the person you know"
    # )
    # languages_spoken = fields.Char(
    #     help="List the languages you speak fluently",
    #     string="Languages Spoken",
    # )
    # software_known = fields.Char(
    #     string="Software",
    #     help="List the software/tools you are proficient in"
    # )
    
    # declare_accuracy = fields.Selection([
    #     ('yes', 'Yes'),
    #     ('no',  'No'),
    # ], string="I certify that all the information provided is accurate and complete.",
    #    default='no', required=True)

    # declare_data = fields.Selection([
    #     ('yes', 'Yes'),
    #     ('no',  'No'),
    # ], string="I agree to the processing of my personal data for recruitment purposes.",
    #    default='no', required=True)
    
    
    # portfolio_url = fields.Char(
    #     string="Portfolio / Website URL",
    #     help="If you have an online portfolio or personal website, paste the link here"
    # )
    
    
    # @api.depends('nationality_1_id', 'nationality_2_id', 'country_residence_id')
    # def _compute_nationality_differs(self):
    #     for rec in self:
    #         # If no residence, we can't decide—hide visa by default
    #         if not rec.country_residence_id:
    #             rec.nationality_differs = False
    #         else:
    #             # Show visa only if neither nationality matches residence
    #             same_as_residence = (
    #                 rec.nationality_1_id == rec.country_residence_id
    #                 or rec.nationality_2_id == rec.country_residence_id
    #             )
    #             rec.nationality_differs = not same_as_residence

    
    
    # def create_employee_from_applicant(self):
    #     self.ensure_one()
    #     action = super(HrApplicant, self).create_employee_from_applicant()
    #     employee = self.env['hr.employee'].browse(action.get('res_id'))
    #     # write all your fields, including country_id:
    #     employee.write({
    #         'job_id': self.job_id.id,
    #         'job_title': self.job_id.name,
    #         'department_id': self.department_id.id,
    #         'work_email': self.department_id.company_id.email or self.email_from,
    #         'work_phone': self.department_id.company_id.phone,
    #         'country_id': self.nationality_1_id.id,   # <-- here
    #     })
    #     return action
