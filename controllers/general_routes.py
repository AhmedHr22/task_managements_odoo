from odoo.exceptions import ValidationError
from odoo import fields,http
import json
from odoo.http import request,Response
from datetime import date,datetime

class GeneralRoutes(http.Controller):
    def get_records(self,attributes,model):
        try :
            records = request.env[model].sudo().search_read([],fields=attributes)

            if records:
                return records
            else:
                return []
        except Exception as e:
            import logging
            logging.warning(f'\n\n >>>>>>>>>>>>>>>>>>>>>>>>>>>>>>> error in get_records >>>>>>>>>>>>>>>>>>>>>> {e} \n\n')


    def get_record_by_id(self,model,id):
        return request.env[model].sudo().browse(id)


    def custom_serializer(self,obj):
        if isinstance(obj,date):
            return obj.strftime('%y-%m-%d')
        raise TypeError(f"type{type(obj)} is not serializable")
    

    @http.route("/api/<string:model>",auth='public',methods=['GET'],csrf=False,type='http')
    def get_records_route(self,model):
        try:
            attributes = request.params.get("attributes")
            import logging
            logging.info(f'\n\n >>>>>>>>>>>>>>>>>>>>>>>>>>>>>>> info >>>>>>>>>>>>>>>>>>>>>>attributes_params : {attributes} \n\n')
            
            if not attributes :
                attributes = request.httprequest.headers.get("attributes")
                import logging
                logging.info(f'\n\n >>>>>>>>>>>>>>>>>>>>>>>>>>>>>>> info >>>>>>>>>>>>>>>>>>>>>>attribute_header : {attributes} \n\n')
            
            if attributes:
                attributes = attributes.split(',')
                import logging
                logging.info(f'\n\n >>>>>>>>>>>>>>>>>>>>>>>>>>>>>>> info >>>>>>>>>>>>>>>>>>>>>>attributes_list : {attributes} \n\n')
            else:
                attributes=[]

            records = self.get_records(attributes=attributes,model=model)
            import logging
            logging.info(f'\n\n >>>>>>>>>>>>>>>>>>>>>>>>>>>>>>> info >>>>>>>>>>>>>>>>>>>>>>records : {records} \n\n')
            record_number = len(records)
            logging.info(f'\n\n >>>>>>>>>>>>>>>>>>>>>>>>>>>>>>> info >>>>>>>>>>>>>>>>>>>>>>record_number : {record_number} \n\n')

            if not records:
                return Response(json.dumps({'status':'400','error': 'No records found'}), content_type='application/json')
            return Response(json.dumps({'method':'GET','status':'200',"records":records,"nombrerecords":record_number},default=self.custom_serializer))
        except Exception as e:
            return Response(json.dumps({'status':'500','error': f"failed to get records {e}"}),content_type='application/json')


    @http.route("/api/<string:model>/<int:id>",auth='public',methods=['GET'],csrf=False,type='http')
    def get_record_by_id_route(self,model,id):
        try:
            record = self.get_record_by_id(model,int(id))
            import logging
            logging.info(f'\n\n >>>>>>>>>>>>>>>>>>>>>>>>>>>>>>> info >>>>>>>>>>>>>>>>>>>>>>record : {record} \n\n')

            if not record:
                return Response(json.dumps({'status':'400','error': 'No records found'},),mimetype='application/json')
            
            record_data = record.read()[0]
            logging.info(f'\n\n >>>>>>>>>>>>>>>>>>>>>>>>>>>>>>> info >>>>>>>>>>>>>>>>>>>>>>record_data : {record_data} \n\n')

            
            return Response(json.dumps(record_data,default=self.custom_serializer), mimetype='application/json')
        except Exception as e:
            return Response(json.dumps({'status':'500','error': f"failed to get records by id {e}"}),mimetype='application/json')


    @http.route("/api/<string:model>",auth="public",methods=['POST'],type='json',csrf=False)
    def post_record_route(self,model):
        try:
            record_data = request.jsonrequest

            if not record_data:
                return {'status':'400','error':'record_data is empty'}

            if 'id' in record_data:
                record_data.pop('id')

            new_record = request.env[model].sudo().create(record_data)

            response = {
                'methode':'create',
                'status':'200',
                'message':f'record created with success : {new_record.id}'
            }
            return response
        except Exception as e:
            response = {
                'status':'500',
                'message':str(e)
            }
            return response


    @http.route('/api/<string:model>/<int:id>',auth='public',type='json',methods=['PUT'],csrf=False)    
    def update_record_route(self,model,id):
        try:
            record_data = request.jsonrequest

            if not record_data:
                return {'status':'400','error':'record_data is empty'}

            record = self.get_record_by_id(model=model,id=id)

            if 'id' in record_data:
                record_data.pop('id')

            record.sudo().write(record_data)

            response ={
                'methode': 'update',
                'status':'200',
                'message':f'record updated with success'      
            }
            return response
        except Exception as e:
            return {'status':'400','error':f'update failed {e}'}


    @http.route('/api/<string:model>/<int:id>',type='http',auth='public',csrf=False,methods=['DELETE'])
    def record_delete_route(self,model,id):
        try:
            record = self.get_record_by_id(model,id)

            if not record:
                return Response(json.dumps({'status':'400','error':'record not found in delete_record_route'}),content_type='application/json')
            
            record.sudo().unlink()

            return Response(json.dumps({'methode':'DELETE','status':'200','record' : id , 'message':'record deleted with success'}))
        except Exception as e:
            return Response(json.dumps({'status':'400','error':'delete failed'}),content_type="application/json")


