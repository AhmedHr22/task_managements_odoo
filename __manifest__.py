{
    'name':'Module de gestion des taches',
    'depends':['base'],
    'data':[
        "security/res_groups.xml",
        "security/ir.model.access.csv",
        "security/model_rule.xml",     
        "wizard/task_wizard_view.xml",
        "data/category.management.csv",
        "views/task.xml",
        "views/category.xml",
        "views/user.xml",
        "views/menu_items_task.xml",
        "report/wizard_report_template.xml",
        "report/wizard_report.xml",
        "report/task_details_template.xml",
        "report/report.xml"
        
    ],
    'license':'LGPL-3',
    'installable':True,
    'application':True,
    
}