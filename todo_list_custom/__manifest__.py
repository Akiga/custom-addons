# __manifest__.py
{
    'name': 'To-Do List',
    'version': '1.0',
    'summary': 'Simple To-Do List Module',
    'author': 'Huynh Tan Manh',
    'category': 'Productivity',
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
        'views/todo_task_views.xml',
    ],
    'installable': True,
    'application': True,
}