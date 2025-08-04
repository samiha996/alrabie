{
    'name': "Alrabie Job Additional Info",
    'version': '1.0',
    'summary': "Add extra fields to Job Positions and Applicants",
    'category': 'Human Resources',
    'author': "Samiha",
    'license': 'LGPL-3',
    'depends': [
        'hr_recruitment',
        'website_hr_recruitment',
    ],
    'data': [
        'security/ir.model.access.csv',
        'views/hr_applicant_views.xml',
        # 'views/website_hr_recruitment_inherit.xml',
    ],
    'assets': {
        'web.assets_frontend': [
            'alrabie_website_job_additional_info/static/src/js/visa_toggle.js',
            # 'alrabie_website_job_additional_info/static/src/js/multi_step_form.js',

        ],
    },
    'installable': True,
    'application': True,
    'auto_install': False,
}
