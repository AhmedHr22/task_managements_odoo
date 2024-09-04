from odoo import api,fields,models
from odoo.exceptions import ValidationError

# tache6
class TaskWizard(models.TransientModel):
    _name='task.wizard.management'
    _description="a wizard module"

    category_id = fields.Many2one('category.management',string='category')
    due_date_start = fields.Date(string='Date echeance debut')
    due_date_end = fields.Date(string='Date echeance fin')
    state = fields.Selection([
        ('brouillon','Brouillon'),
        ('en_cour','En cour'),
        ('terminer','Terminer')
        ],string='Etat')
    only_late = fields.Boolean(default=False,string="Uniquement en retard")


    # @api.constrains('due_date_start','due_date_end')
    @api.onchange('due_date_start','due_date_end')
    def check_due_date(self):
        for rec in self:
            if rec.due_date_start and rec.due_date_end:
                if rec.due_date_start > rec.due_date_end:
                    raise ValidationError('date echeance debut > date echeance fin')


    def print_report(self):
        import logging
        log = logging.getLogger()
        log.info(f"\n--------------self.category_id------------------- {self.category_id}" )
        
        data = {
            'category_id': self.category_id.id,
            'due_date_start': self.due_date_start,
            'due_date_end': self.due_date_end,
            'state': self.state,
            'only_late': self.only_late,
            "other_info": "aaaaaaa"
        }

        log.info(f"\n--------------------------------- {data}")
        return self.env.ref('task_managments.wizard_report_action').report_action(self,data=data)
    