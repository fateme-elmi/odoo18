{
    "name": "Iran - Contact Reports",
    "version": "2.0",
    "author": "Elmi",
    "website": "https://www.linkedin.com/in/fateme-elmi/",
    "category": "Contact/Localizations/Reporting",
    'summary': "Iranian Contact Reports",
    'description': """
            Contact reports for Iran.
            ================================
    """,
    "depends": [
        'contacts','base','web','account'
        ],
    "data": [
        'report/ir_actions_report.xml',
        'report/contact_report.xml'
    ],
    'assets': {
        'web.report_assets_common': [
            '/contact_reports/static/src/css/style.css',
   ]
        
},
    'installable': True,
    'auto_install': []
}
