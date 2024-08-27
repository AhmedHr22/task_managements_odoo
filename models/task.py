from odoo import api,models,fields
from odoo.exceptions import ValidationError
from datetime import datetime

class Task(models.Model):
    _name="task.management"
    _description="""a model for task managements"""

    title = fields.Char(string='Titre',required=True)
    description = fields.Text(string='Description',required=True)

    due_date = fields.Date(string="Date échéance")
    delay = fields.Boolean(string="Retard",default=False,compute='compute_delay')
    
    priority = fields.Selection(
        [("basse","Basse"),
         ("moyenne","Moyenne"),
         ("haute","Haute")],
         default='basse',
         required=True,
         string="Priorité"
         )
    patern = fields.Char(string="Motif")
    category_id = fields.Many2one('category.management', string='Catégorie')
    user_id = fields.Many2one('res.users',string='utilisateur',default=lambda self: self.env.user)
    state = fields.Selection([
        ("brouillon","Brouillon"),
        ("en cour","En cour"),
        ("terminer","Terminer")],
        default="brouillon",required=True,string="Etat")
    depandance = fields.Boolean(,string="Depandance")

    @api.depends('due_date')
    def compute_delay(self):
        today = datetime.today().date()
        for rec in self:
            if rec.due_date:
                rec.delay = today > rec.due_date
            else :
                rec.delay = False
            
        # for rec in self:
        #     if rec.due_date < datetime.now():
        #         rec.delay = False
    
    def verify_dependency(self):
        for rec in self:
            
    def start(self):
        for rec in self:

            rec.state = 'en cour'

    def in_draft(self):
        for rec in self:
            rec.state = "brouillon"

    def terminate(self):
        for rec in self:
            rec.state = "terminer"

    def unlink(self):
        # for rec in self:
        #     if rec.state == 'brouillon':
        #         super(Task,rec).unlink()
        
        for rec in self:
            if rec.state != "brouillon":
                raise ValidationError("the state must be in 'brouillon'")
            
        return super(Task, self).unlink()


    

    # def write(self,vals):
    #     for rec in self:
    #         if rec.state == "terminer":
    #             raise ValueError("the task that in 'terminer' state cannot be modified")
                
    #     super(Task,self).write(vals)