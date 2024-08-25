from odoo import api,fields,models

class Category(models.Model):
    _name="category.management"
    _description = """a module for category managements"""
    _rec_name ="titled"
    
    _sql_constraints = [
        ('unique_titled', 'unique(titled)','titled must be unique')
    ]

    titled = fields.Char(string='Intitulé',required=True)

    def task_by_category_action(self):
        return {
            'name':'task by categorie action',
            'type' : 'ir.actions.act_window',
            'view_mode': 'tree,form',
            'res_model':'task.management',
            'domain':[('category_id','=',self.id)]
        }



