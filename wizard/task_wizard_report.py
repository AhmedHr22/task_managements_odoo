from odoo import api,fields,models
from datetime import datetime
from odoo.exceptions import ValidationError
# tache6
class TaskWizardReport(models.AbstractModel):
    _name="report.task_managments.report_task_wizard_template"
    _description = 'an abstract model'


    @api.model
    def _get_report_values(self,docids,data=None):
        import logging

        # logging.warning(f'data : {data}')
        # logging.warning(f'docids : {docids}')        
        domain =[]

        category_id = data.get('category_id')
        due_date_start = data.get('due_date_start')
        due_date_end = data.get('due_date_end')
        state = data.get('state')
        only_late = data.get('only_late')
 
        # logging.warning(f'category : {category_id} \n due_date_start : {type(due_date_start)} \n due_date_end : {due_date_end} \n  state:{state} \n only_late: {type(only_late)}')
        logging.warning(f"\n\n create_uid : {self.create_uid} \n active_id : {self.active_id} \n user_id : {self.user_id}  \n\n")

        if category_id:
            domain +=[('category_id','=', category_id)]
                
        if due_date_start:
            domain += [('due_date','>',due_date_start)]

        if due_date_end:
            domain += [('due_date', '<',due_date_end)]

        if state:
            domain += [('state','=',state)]


        # logging.warning(f'\n\n =================== domain : {domain} \n\n')

        docs = self.env['task.management'].search(domain)

        if only_late:
            docs = docs.filtered(lambda task: task.delay)
            # logging.warning(f"\n\ndocs :{docs.filtered(lambda task: task.due_date <today)} \n today:{today} \n\n")
        return {
            'docs':docs
        }

