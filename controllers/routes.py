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
        import logging
        logging.info(f'\n\n >>>>>>>>>>>>>>>>>>>>>>>>>>>>>>> info >>>>>>>>>>>>>>>>>>>>>>obj: {obj} \n\n')
        if isinstance(obj,date):
            return obj.strftime('%y-%m-%d')
        raise TypeError(f"type{type(obj)} is not serializable")
    

    @http.route('/api/tasks', type='http', auth='public', methods=['GET'], csrf=False)
    def get_tasks_route(self):
            try:
                tasks= self.get_tasks(['id', 'title','delay','priority','patern','category_id','due_date','user_id','state','previous_task_id','create_date'])
                tasks_number = len(tasks)
            
                if not tasks:
                    return Response(json.dumps({'status':'400','error': 'No tasks found'}), content_type='application/json')
                return Response(json.dumps({'method':'GET','status':'200',"tasks":tasks,"nombreTasks":tasks_number},default=self.custom_serializer), content_type='application/json')
            except Exception as e:
                return Response(json.dumps({'status':'500','error': 'failed to get tasks'}), content_type='application/json')


    @http.route('/api/tasks/<int:task_id>',type="http",auth="public",methods=['GET'],csrf=False)
    def get_tasks_by_id_route(self,task_id):
        try:
            task = self.get_tasks_by_id(int(task_id))

            if not task:
                return Response(json.dumps({'status':'400','error': 'No tasks found'}), mimetype='application/json')
            
            # Convert task record to dict before serializing
            task_data = task.read()[0] 
            return Response(json.dumps(task_data, default=self.custom_serializer), mimetype='application/json')
        except Exception as e:
            return Response(json.dumps({'status':'500','error': 'failed to get tasks by id'}), mimetype='application/json')
    
    
    @http.route('/api/tasks',type='json',auth='public',methods=['POST'],csrf=False)
    def post_task_route(self):
        try:
            # task_data from postman or mobile app  
            task_data = request.jsonrequest

            # verify if the data is null
            if not task_data:
                return {'status':'400','error':'task_data is empty'}

            # remove the id from task_data
            if 'id' in task_data:
                task_data.pop('id')

            new_task = request.env['task.management'].sudo().create(task_data)

            response = {
                'methode':'create',
                'status':'200',
                'message':f'task created with success : {new_task.id}'
            }
            return response
        except Exception as e:
            response = {
                'status':'500',
                'message':str(e)
            }
            return response
         

    @http.route('/api/tasks/<int:task_id>',auth='public',type='json',methods=['PUT'],csrf=False)    
    def update_task_route(self,task_id):     
        try:
            task_data = request.jsonrequest
            
            # verify if the data is null
            if not task_data:
                return {'status':'400','error':'task_data is empty'}
            
            # task = request.env['task.management'].sudo().browse(task_id)
            task = self.get_tasks_by_id(task_id)

            if not task:
                return {'status':'400','error':'task not found'}

            
            if 'id' in task_data: 
                task_data.pop('id')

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
            task= request.env['task.management'].browse(task_id)
            task = self.get_tasks_by_id(task_id)

            if not task:
                return Response(json.dumps({'status':'400','error':'task not found in delete_task_route'}),content_type='application/json')

            task.sudo().unlink()

            return Response(json.dumps({'methode':'DELETE','status':'200','task' : task_id , 'message':'task deleted with success'}))
        except Exception as e:
             return Response(json.dumps({'status':'400','error':'delete failed'}),content_type="application/json")
              


