from odoo import models, fields, api, _


class ResPartner(models.Model):
    _inherit = 'res.partner'
    
    city = fields.Char(string='City', help='City of the partner')
    country_id = fields.Many2one('res.country', string='Country', help='Country of the partner')
