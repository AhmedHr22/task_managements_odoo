from odoo import http
from odoo.http import request, Response
import json
import logging 
from datetime import date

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
         try:
              logging.warning(f'\n\n >>>>>>>>>>>>>>>>>>>>>>>>>>>>>>> info in get_tasks_by_id>>>>>>>>>>>>>>>>>>>>>> id :  {id} \n\n')
              task = request.env['task.management'].sudo().browse(id)
              logging.warning(f'\n\n >>>>>>>>>>>>>>>>>>>>>>>>>>>>>>> info in get_tasks_by_id>>>>>>>>>>>>>>>>>>>>>> task :  {task} \n\n')
              if task:
                   return task
              else:
                   return []
              
         except Exception as e:
              logging.warning(f'\n\n >>>>>>>>>>>>>>>>>>>>>>>>>>>>>>> error in get_tasks_by_id >>>>>>>>>>>>>>>>>>>>>> {e} \n\n')
    

    def custom_serializer(self,obj):
                if isinstance(obj,date):
                    return obj.strftime('%y-%m-%d')
                raise TypeError(f"type{type(obj)} is not serializable")
    

    @http.route('/api/tasks', type='http', auth='public', methods=['GET'], csrf=False)
    def get_tasks_route(self):
            tasks= self.get_tasks(['id', 'title','delay','priority','patern','category_id','due_date','user_id','state','previous_task_id',])
            tasks_number = len(tasks)
            
            import logging
            logging.info(f'\n\n >>>>>>>>>>>>>>>>>>>>>>>>>>>>>>> info in get_tasks_route >>>>>>>>>>>>>>>>>>>>>>tasks = {tasks} \n\n')
           
            if not tasks:
                return Response(json.dumps({'error': 'No tasks found in get_tasks_route'}), content_type='application/json')
            return Response(json.dumps({"tasks":tasks,"nombreTasks":tasks_number},default=self.custom_serializer), content_type='application/json')
    

    @http.route('/api/task/<int:task_id>',type="http",auth="public",methods=['GET'],csrf=False)
    def get_tasks_by_id_route(self,task_id):
        task = self.get_tasks_by_id(int(task_id))

        import logging
        logging.warning(f'\n\n >>>>>>>>>>>>>>>>>>>>>>>>>>>>>>> info in get_tasks_by_id_route >>>>>>>>>>>>>>>>>>>>>> task_id : {task} \n\n')

        if not task:
            return Response(json.dumps({'error': 'No tasks found'}), mimetype='application/json')
        
        # Convert task record to dict before serializing
        task_data = task.read()[0] if task else {}
        return Response(json.dumps(task_data, default=self.custom_serializer), mimetype='application/json')
    
    
    @http.route('/api/task',type='http',auth='public',methods=['POST'],csrf=False)
    def post_task(self):
         task_data = request.jsonrequest

         try:
              task = {
                   'name':task_data.get('name'),
                   'title':task_data.get('title'),
                   'due_date':task_data.get('due_date'),
                   'delay':task.get('delay'),
                   'priority':task_data.get('priority'),
                   'patern':task_data.get('patern'),
                   'state':task_data.get('state'),
              }

              if not task:
                   return Response(json.dumps({'error':'no task posted'},mimetype='application/json'))
              new_task = request.env['task.management'].sudo().create(task)

              response = {
                   'success':True,
                   'task_id':new_task.id
              }
              return Response(json.dumps(response,content_type='application/json'))
         except Exception as e:
              return Response(json.dumps(task), mimetype='application/json')
         