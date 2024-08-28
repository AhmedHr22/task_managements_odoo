from odoo import api,models,fields
from odoo.exceptions import ValidationError
from datetime import datetime

class Task(models.Model):
    _name="task.management"
    _description="""a model for task managements"""
    _rec_name = 'title'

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
    previous_task_id = fields.Many2one('task.management',string="Tache Depandante")
    is_travail_category = fields.Boolean(compute='compute_is_travail_category')
    # titled = fields.Char(related='category_id.titled',string="Intitule")
    
    
    #tache1  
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
    
    # tache4
    @api.constrains('previous_task_id', 'state')
    def check_previous_task_state(self):
        for rec in self:
            if rec.state != 'brouillon' and rec.previous_task_id and rec.previous_task_id.state != "terminer":
                raise ValidationError('la tache depandante ne peut pas commencer tant que la tache precedante n est pas terminer')
            
    @api.depends('category_id')
    def compute_is_travail_category(self):
        for rec in self:
            rec.is_travail_category = (rec.category_id == rec.env.ref('task_managments.category_travail', raise_if_not_found=False))
            
            # if rec.category_id: 
            #     if(rec.category_id == rec.env.ref('task_managments.category_travail')):
            #         return True
            #     else:
            #        return False
            # else:
            #     return False


    

    # def write(self,vals):
    #     for rec in self:
    #         if rec.state == "terminer":
    #             raise ValueError("the task that in 'terminer' state cannot be modified")
                
    #     super(Task,self).write(vals)