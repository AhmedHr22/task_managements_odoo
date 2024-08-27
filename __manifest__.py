{
    'name':'Module de gestion des taches',
    'depends':['base'],
    'data':[
        "security/res_groups.xml",
        "security/ir.model.access.csv",
        "security/model_rule.xml",
        # "security/model_access.xml",
        "data/category.management.csv",
        "views/task.xml",
        "views/category.xml",
        "views/user.xml",
        "views/menu_items_task.xml",
        
    ],
    'license':'LGPL-3',
    'installable':True,
    'application':True,
    
}