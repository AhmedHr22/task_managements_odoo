from odoo import models,api,fields


class User(models.Model):
    _inherit = 'res.users'


    def task_by_category_action(self):
        return {
            'name':'task by categorie action',
            'type' : 'ir.actions.act_window',
            'view_mode': 'tree,form',
            'res_model':'task.management',
            'domain':[('user_id','=',self.id)]
        }
    
    # def task_by_category_action(self):
    #     return {
    #         'name':'task by categorie action',
    #         'type' : 'ir.actions.act_window',
    #         'view_mode': 'tree,form',
    #         'res_model':'task.management',
    #         'domain':[('create_uid','=',self.id)]
    #     }