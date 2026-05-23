# -*- coding: utf-8 -*-
from odoo import models, fields, api, exceptions
from datetime import date


class Prestamo(models.Model):
    _name = 'biblioteca.prestamo'
    _description = 'Contiene los préstamos de libros realizados'
    _rec_name = 'idPrestamo'

    idPrestamo    = fields.Char('ID Préstamo', required=True, default='')
    fechaInicio   = fields.Date('Fecha de préstamo', required=True, default=date.today())
    fechaDevol    = fields.Date('Fecha de devolución prevista', required=True, default=date.today())
    devuelto      = fields.Boolean('Devuelto', default=False)
    notas         = fields.Text('Notas adicionales', default='')

    socio = fields.Many2one(
        'biblioteca.socio',
        string='Socio',
        required=True,
        ondelete='restrict'
    )

    libro = fields.Many2one(
        'biblioteca.libro',
        string='Libro',
        required=True,
        ondelete='restrict'
    )

    _sql_constraints = [
        ('prestamo_pk', 'unique(idPrestamo)',
         'Ya existe un préstamo con ese identificador.')
    ]

    @api.constrains('fechaInicio', 'fechaDevol')
    def comprobaciones(self):
        for rec in self:
            if rec.fechaDevol < rec.fechaInicio:
                raise exceptions.ValidationError(
                    'La fecha de devolución no puede ser anterior a la fecha de préstamo.')

    @api.onchange('idPrestamo')
    def _set_upper(self):
        if self.idPrestamo: self.idPrestamo = str(self.idPrestamo).upper()
