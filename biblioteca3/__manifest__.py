# -*- coding: utf-8 -*-
{
    'name': 'biblioteca',
    'version': '18.0.1.0.0',
    'summary': 'Módulo para gestionar una biblioteca',
    'description': 'Gestiona los libros, socios y préstamos de la biblioteca.',
    'author': 'Enrique Triguero Serrano',
    'website': 'https://www.miweb.com',
    'category': 'Biblioteca',
    'depends': ['base'],
    'data': [
        'security/security.xml',
        'security/ir.model.access.csv',
        'views/prestamo_view.xml',
        'views/socio_view.xml',
        'views/libro_view.xml',
        'demo/demo.xml',
    ],
    'installable': True,
    'application': True,
}
