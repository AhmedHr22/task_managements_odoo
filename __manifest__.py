{
    'name':'task_managements',
    'depends':['base'],
    'data':[
        "security/ir.model.access.csv",
        "views/task.xml",
        "views/category.xml",
        "views/menu_items_task.xml",
        "data/category.managements.csv"
    ],
    'license':'LGPL-3',
    'installable':True,
    'application':True,
    
}