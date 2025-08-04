# your_module/controllers/main.py

import json
from odoo.addons.website_hr_recruitment.controllers.main import WebsiteHrRecruitment
from odoo.http import request
from odoo import http

class WebsiteHrRecruitmentExt(WebsiteHrRecruitment):
    
    

    def insert_record(self, request, model, values, custom, meta=None):
        # 1) Call the core to create the hr.applicant
        action = super().insert_record(request, model, values, custom, meta=meta)

        # 2) Extract the new applicant ID
        res_id = None
        if isinstance(action, dict):
            res_id = action.get('res_id') or action.get('id')
        elif isinstance(action, int):
            res_id = action

        # 3) If it's an hr.applicant, parse & persist education and employment
        if model.model == 'hr.applicant' and res_id:

            # — Education —
            edu_json = request.params.get('education_json')
            print(">>> insert_record: received education_json =", edu_json)
            if edu_json:
                try:
                    rows = json.loads(edu_json)
                    edu_vals = []
                    for e in rows:
                        if not e.get('level'):
                            continue
                        edu_vals.append({
                            'applicant_id':    res_id,
                            'level':           e['level'],
                            'institution':     e['institution'],
                            'field_of_study':  e['field_of_study'],
                            'graduation_year': e.get('graduation_year') or False,
                            'certifications':  e['certifications'],
                        })
                    if edu_vals:
                        request.env['hr.applicant.education'].sudo().create(edu_vals)
                        print(f">>> Created {len(edu_vals)} education lines for applicant {res_id}")
                except Exception as ex:
                    print(">>> Error creating education lines:", ex)

            # — Employment —
            emp_json = request.params.get('employment_json')
            print(">>> insert_record: received employment_json =", emp_json)
            if emp_json:
                try:
                    rows = json.loads(emp_json)
                    emp_vals = []
                    for e in rows:
                        if not e.get('company_name'):
                            continue
                        emp_vals.append({
                            'applicant_id':       res_id,
                            'company_name':       e['company_name'],
                            'job_title':          e['job_title'],
                            'start_date':         e['start_date'],
                            'end_date':           e.get('end_date') or False,
                            'work_city':         e['work_city'],
                            'work_country':      int(e['work_country_id']) ,
                            'salary':             e.get('salary') or 0.0,
                            
                        })
                    if emp_vals:
                        request.env['hr.applicant.employment'].sudo().create(emp_vals)
                        print(f">>> Created {len(emp_vals)} employment lines for applicant {res_id}")
                except Exception as ex:
                    print(">>> Error creating employment lines:", ex)

        return action
