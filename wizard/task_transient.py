from odoo import api,fields,models

# class TaskTransient(models.TransientModel):

#     _name='task.transient.management'
#     _description="a wizard module"

#     category_id = fields.Many2one('category.management',string='category')
#     due_date_start = fields.Date(string='Date echeance debut')
#     due_date_end = fields.Date(string='Date echeance fin')
#     state = fields.Selection([
#         ('brouillon','Brouillon'),
#         ('en_cour','En cour'),
#         ('terminer','Terminer')
#         ],string='Etat')
#     only_late = fields.Boolean(default=False,string="Uniquement en retard")

class TaskWizard(models.AbstractModel):
    _name = 'report.task_managments.'
    _description = 'report from wizard'

    def _get_report_values(self,docids,data=None):
        docs = self.env['task.management'].search()
        return {
            'docs' :docs
        }