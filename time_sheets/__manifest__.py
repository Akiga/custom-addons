# __manifest__.py
{
    'name': 'Time Sheets Management',
    'version': '1.0',
    'summary': 'Time Sheets Management Module',
    'author': 'Huynh Tan Manh',
    'category': 'Productivity',
    'depends': ['base', 'hr'],
    'data': [
        'security/ir.model.access.csv',
        'views/time_sheets_views.xml',
        'views/time_sheet_report_views.xml',
    ],
    'installable': True,
    'application': True,
}