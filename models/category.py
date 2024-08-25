from odoo import api,fields,models

class Category(models.Model):
    _name="category.management"
    _description = """a module for category managements"""
    _rec_name ="titled"
    
    _sql_constraints = [
        ('unique_titled', 'unique(titled)','titled must be unique')
    ]

    titled = fields.Char(string='Intitulé',required=True)



