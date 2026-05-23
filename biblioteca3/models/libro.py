# -*- coding: utf-8 -*-
from odoo import models, fields, api, exceptions
import re


class Libro(models.Model):
    _name = 'biblioteca.libro'
    _description = 'Contiene los libros disponibles en la biblioteca'
    _rec_name = 'idIsbn'

    idIsbn      = fields.Char('ISBN', required=True, default='')
    titulo      = fields.Char('Título', required=True, default='')
    autor       = fields.Char('Autor', required=True, default='')
    editorial   = fields.Char('Editorial', default='')
    anio        = fields.Integer('Año de publicación', default=2000)
    genero      = fields.Selection([
        ('ficcion', 'Ficción'),
        ('no_ficcion', 'No ficción'),
        ('ciencia', 'Ciencia'),
        ('historia', 'Historia'),
        ('infantil', 'Infantil'),
        ('otro', 'Otro'),
    ], string='Género', required=True, default='ficcion')
    disponible  = fields.Boolean('Disponible', default=True)

    prestamos = fields.One2many(
        'biblioteca.prestamo',
        'libro',
        string='Préstamos realizados',
        readonly=True
    )

    _sql_constraints = [
        ('isbn_pk', 'unique(idIsbn)',
         'Ya existe un libro con ese ISBN.')
    ]

    @api.constrains('idIsbn')
    def validar_idIsbn(self):
        patron = re.compile(r'[0-9A-Za-z\-]+')
        for rec in self:
            if patron.search(rec.idIsbn) is None:
                raise exceptions.ValidationError('ISBN incorrecto.')

    @api.onchange('idIsbn', 'titulo', 'autor')
    def _set_upper(self):
        if self.idIsbn: self.idIsbn = str(self.idIsbn).upper()
        if self.titulo: self.titulo = str(self.titulo).upper()
        if self.autor:  self.autor  = str(self.autor).upper()
