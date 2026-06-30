{
    'name': 'Employee Attendance Portal',
    'version': '18.0.1.0.0',
    'category': 'Human Resources',
    'summary': 'Secure public portal for employee check-in/out with GPS and PIN authentication',
    'description': """
Employee Attendance Portal
===============================
A lightweight, secure, bilingual (Arabic/English) attendance portal for
employees and field staff who do not have Odoo user accounts.

Features
--------
* Login with Employee Code (Badge ID) + PIN — no Odoo user account needed
* GPS location capture on check-in and check-out
* Bilingual UI (Arabic / English) with one-click toggle
* Records timezone, IP address, and browser on every punch
* Native integration with hr.attendance (no separate attendance model)
* Clean, mobile-first, single-page interface
* PIN re-verification required for every check-in and check-out

Security
--------
Each employee authenticates using their Badge ID (hr.employee.barcode) and
PIN (hr.employee.pin). No session is stored, so one employee can never
check in or out on behalf of another.
""",
    'author': 'Ahmed Farouk',
    'license': 'LGPL-3',
    'depends': ['hr_attendance', 'portal', 'web'],
    'data': [
        'security/ir.model.access.csv',
        'views/attendance_portal_template.xml',
        'views/hr_attendance_view_inherit.xml',
    ],
    'images': ['static/img/company_logo.png'],
    'installable': True,
    'application': False,
}
