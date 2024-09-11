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
            if tasks :
                return tasks
            else:
                return []
        except Exception as e:
            import logging
            logging.warning(f'\n\n >>>>>>>>>>>>>>>>>>>>>>>>>>>>>>> warning >>>>>>>>>>>>>>>>>>>>>> {e} \n\n')

    def get_tasks_by_id(self,id):
         try:
              tasks = self.env['task.management'].sudo().browse(id)
              logging.warning(f'\n\n >>>>>>>>>>>>>>>>>>>>>>>>>>>>>>> info >>>>>>>>>>>>>>>>>>>>>> {tasks} \n\n')
         except Exception as e:
              logging.warning(f'\n\n >>>>>>>>>>>>>>>>>>>>>>>>>>>>>>> error >>>>>>>>>>>>>>>>>>>>>> {e} \n\n')
    
    def custom_serializer(self,obj):
                if isinstance(obj,date):
                    return obj.strftime('%y-%m-%d')
                raise TypeError(f"type{type(obj)} is not serializable")
    
    @http.route('/api/tasks', type='http', auth='public', methods=['GET'], csrf=False)
    def get_tasks_route(self):
            tasks= self.get_tasks(['id', 'title','delay','priority','patern','category_id','due_date','user_id','state','previous_task_id',])
            tasks_number = len(tasks)

            
            import logging
            logging.info(f'\n\n >>>>>>>>>>>>>>>>>>>>>>>>>>>>>>> info >>>>>>>>>>>>>>>>>>>>>> {tasks} \n\n')
            if not tasks:
                return Response(json.dumps({'error': 'No tasks found in get_tasks_route'}), content_type='application/json')
            return Response(json.dumps({"tasks":tasks,"nombreTasks":tasks_number},default=self.custom_serializer), content_type='application/json')
    
    @http.route('/api/tasks_by_id',type="http",auth="public",methods=['GET'],csrf=False)
    def get_tasks_by_id(self,**kwargs):
         tasks = request.jsonrequest
         task_id = tasks