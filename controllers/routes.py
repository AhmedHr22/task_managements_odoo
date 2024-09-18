from odoo import http,fields
from odoo.http import request, Response
import json
import logging 
from datetime import date,datetime
from odoo.exceptions import ValidationError

# tache9
class ProductController(http.Controller):
    def get_tasks(self,attributes):
        try:
            tasks = request.env['task.management'].sudo().search_read([], fields=attributes)
            import logging
            logging.info(f'\n\n >>>>>>>>>>>>>>>>>>>>>>>>>>>>>>> info in get_tasks >>>>>>>>>>>>>>>>>>>>>> tasks : {tasks} \n\n')
           
            if tasks :
                return tasks
            else:
                return []
        except Exception as e:
            import logging
            logging.warning(f'\n\n >>>>>>>>>>>>>>>>>>>>>>>>>>>>>>> error in get_tasks >>>>>>>>>>>>>>>>>>>>>> {e} \n\n')


    def get_tasks_by_id(self,id):
        return request.env['task.management'].sudo().browse(id)

    def custom_serializer(self,obj):
        if isinstance(obj,date):
            return obj.strftime('%y-%m-%d')
        raise TypeError(f"type{type(obj)} is not serializable")
    
    def verify_selection_value_isvalid(self,field_input,field_in_task_data):
        available_field = request.env['task.management'].fields_get(allfields=[field_input])[field_input]['selection']
        import logging
        logging.info(f'\n\n >>>>>>>>>>>>>>>>>>>>>>>>>>>>>>> info >>>>>>>>>>>>>>>>>>>>>>available_field : {available_field} \n\n')
        available_field_values = [val[0] for val in available_field]
        logging.info(f'\n\n >>>>>>>>>>>>>>>>>>>>>>>>>>>>>>> info >>>>>>>>>>>>>>>>>>>>>>available_field_values : {available_field_values} \n\n')
        if not field_in_task_data in available_field_values:
                raise ValidationError(f"field value must be in {available_field_values}")

    @http.route('/api/tasks', type='http', auth='public', methods=['GET'], csrf=False)
    def get_tasks_route(self):
            try:
                tasks= self.get_tasks(['id', 'title','delay','priority','patern','category_id','due_date','user_id','state','previous_task_id',])
                tasks_number = len(tasks)
                
                import logging
                logging.info(f'\n\n >>>>>>>>>>>>>>>>>>>>>>>>>>>>>>> info in get_tasks_route >>>>>>>>>>>>>>>>>>>>>>tasks = {tasks} \n\n')
            
                if not tasks:
                    return Response(json.dumps({'status':'400','error': 'No tasks found'}), content_type='application/json')
                return Response(json.dumps({'method':'GET','status':'200',"tasks":tasks,"nombreTasks":tasks_number},default=self.custom_serializer), content_type='application/json')
            except Exception as e:
                return Response(json.dumps({'status':'500','error': 'failed to get tasks'}), content_type='application/json')


    @http.route('/api/tasks/<int:task_id>',type="http",auth="public",methods=['GET'],csrf=False)
    def get_tasks_by_id_route(self,task_id):
        try:
            task = self.get_tasks_by_id(int(task_id))

            import logging
            logging.warning(f'\n\n >>>>>>>>>>>>>>>>>>>>>>>>>>>>>>> info in get_tasks_by_id_route >>>>>>>>>>>>>>>>>>>>>> task_id : {task} \n\n')

            if not task:
                return Response(json.dumps({'status':'400','error': 'No tasks found'}), mimetype='application/json')
            
            # Convert task record to dict before serializing
            task_data = task.read()[0] 
            return Response(json.dumps(task_data, default=self.custom_serializer), mimetype='application/json')
        except Exception as e:
            return Response(json.dumps({'status':'400','error': 'failed to get tasks by id'}), mimetype='application/json')
    
    
    @http.route('/api/tasks',type='json',auth='public',methods=['POST'],csrf=False)
    def post_task_route(self):
        try:
            # task_data from postman or mobile app  
            task_data = request.jsonrequest
            import logging
            logging.info(f'\n\n >>>>>>>>>>>>>>>>>>>>>>>>>>>>>>> info task in post_task route >>>>>>>>>>>>>>>>>>>>>>task_data : {task_data} \n\n')   

            # verify if the data is null
            if not task_data:
                return {'status':'400','error':'task_data is empty'}

            # verify the date format 
            due_date_str = task_data.get('due_date')
            logging.info(f'\n\n >>>>>>>>>>>>>>>>>>>>>>>>>>>>>>> due_date : {due_date_str} >>>>>>>>>>>>>>>>>>>>>> \n\n')  
            if due_date_str :
                task_data['due_date'] = fields.Date.to_date(due_date_str)
            if not isinstance(task_data.get('due_date'),date) and not isinstance(task_data.get('due_date'),datetime):
                raise ValidationError("due date must be Date or datetime") 

            # remove the id from task_data
            if 'id' in task_data:
                task_data.pop('id')

            # verify the selection priority  
            self.verify_selection_value_isvalid('priority',task_data.get('priority'))

            #   available_priorities = request.env['task.management'].fields_get(allfields=['priority'])['priority']['selection']
            #   # Extract the priority keys (['basse', 'moyenne', 'haute'])
            #   available_priority_values = [priority[0] for priority in available_priorities]
            #   if not task_data.get('priority') in available_priority_values:
            #        raise ValidationError("Priority must be haute or basse or moyenne")
              
            self.verify_selection_value_isvalid('state',task_data.get('state'))
            #   available_state = request.env['task.management'].fields_get(allfields = ['state'])['state']['selection']
            #   available_state_values = [state[0] for state in available_state]
            #   if not task_data.get('state') in available_state_values:
            #        raise ValidationError('state mus be brouillon or en_cour or terminer') 

            new_task = request.env['task.management'].sudo().create(task_data)
            logging.info(f'\n\n >>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>info task in new_task route >>>>>>>>>>>>>>>>>>>>>>new_task : {new_task} \n\n')  

            response = {
                'methode':'create',
                'status':'200',
                'messgae':f'task created with success : {new_task.id}'
            }

            return response
        except Exception as e:
            response = {
                'status':'400',
                'message':str(e)
            }

            import logging
            logging.warning(f'\n\n >>>>>>>>>>>>>>>>>>>>>>>>>>>>>>> error >>>>>>>>>>>>>>>>>>>>>>response: {response} \n\n')
            return response
         

    @http.route('/api/tasks/<int:task_id>',auth='public',type='json',methods=['PUT'],csrf=False)    
    def update_task_route(self,task_id):     
        try:
            task_data = request.jsonrequest
            
            import logging
            logging.info(f'\n\n >>>>>>>>>>>>>>>>>>>>>>>>>>>>>>> info  >>>>>>>>>>>>>>>>>>>>>>task_id : {task_id} \n\n')
            task = request.env['task.management'].sudo().browse(task_id)
            
            if 'id' in task_data: 
                task_data.pop('id')

            # logging.info(f'\n\n >>>>>>>>>>>>>>>>>>>>>>>>>>>>>>> info  >>>>>>>>>>>>>>>>>>>>>>task_data : {task_data} \n\n')
            # logging.info(f"\n\n >>>>>>>>>>>>>>>>>>>>>>>>>>>>>>> info  >>>>>>>>>>>>>>>>>>>>>>task_data.due_date : {task_data.get('due_date')} \n\n")
            # logging.info(f"\n\n >>>>>>>>>>>>>>>>>>>>>>>>>>>>>>> info  >>>>>>>>>>>>>>>>>>>>>>task_data.due_date.type : {type(task_data.get('due_date'))} \n\n")
            
            # verify the date format 
            due_date_str = task_data.get('due_date')
            logging.info(f'\n\n >>>>>>>>>>>>>>>>>>>>>>>>>>>>>>> due_date : {due_date_str} >>>>>>>>>>>>>>>>>>>>>> \n\n')  
            if due_date_str :
                task_data['due_date'] = fields.Date.to_date(due_date_str)
            if not isinstance(task_data.get('due_date'),date) and not isinstance(task_data.get('due_date'),datetime):
                raise ValidationError("due date has a wrong format")

            self.verify_selection_value_isvalid('priority',task_data.get('priority'))
            self.verify_selection_value_isvalid('state',task_data.get('state'))

            task.sudo().write(task_data)

            response = {
                'methode': 'update',
                'status':'200',
                'message':f'task updated with success'
            }

            return response
        except Exception as e:
            return {'status':'400','error':f'update failed {e}'}
        


    @http.route('/api/tasks/<int:task_id>',auth='public',type='http',methods=['DELETE'],csrf=False)
    def task_delete_route(self,task_id):
        try:
            import logging
            logging.warning(f'\n\n >>>>>>>>>>>>>>>>>>>>>>>>>>>>>>> info >>>>>>>>>>>>>>>>>>>>>>task_id : {task_id} \n\n')

            task= request.env['task.management'].browse(task_id)
            if not task:
                return Response(json.dumps({'status':'400','error':'task not found in delete_task_route'}),content_type='application/json')
            logging.warning(f'\n\n >>>>>>>>>>>>>>>>>>>>>>>>>>>>>>> info >>>>>>>>>>>>>>>>>>>>>>task : {task} \n\n')


            task.sudo().unlink()
            logging.warning(f'\n\n >>>>>>>>>>>>>>>>>>>>>>>>>>>>>>> info >>>>>>>>>>>>>>>>>>>>>>task_deleted : {task} \n\n')


            return Response(json.dumps({'methode':'DELETE','status':'200','task' : task_id , 'message':'task deleted with success'}))
        except Exception as e:
             return Response(json.dumps({'status':'400','error':'delete failed'}),content_type="application/json")
              


