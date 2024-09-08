from odoo import api,fields,models

class Sequence(models.Model):
    _inherit = 'ir.sequence'

    category = fields.Many2one('category.management',string="categorie")
