{
    'name': 'Custom Email to Task',
    'version': '1.0',
    'category': 'Project',
    'summary': 'Create tasks from customer emails with filtering',
    'depends': ['project', 'mail'],
    'data': [
        'security/ir.model.access.csv',
        'views/project_views.xml',
    ],
    'installable': True,
    'application': False,
} 