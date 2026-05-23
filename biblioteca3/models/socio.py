# -*- coding: utf-8 -*-
from odoo import models, fields, api, exceptions
import re


class Socio(models.Model):
    _name = 'biblioteca.socio'
    _description = 'Contiene los socios registrados en la biblioteca'
    _rec_name = 'idDni'

    idDni       = fields.Char('DNI', required=True, default='')
    nombre      = fields.Char('Nombre', required=True, default='')
    apellidos   = fields.Char('Apellidos', required=True, default='')
    telefono    = fields.Char('Teléfono', required=True, default='')
    email       = fields.Char('Email', default='')
    activo      = fields.Boolean('Socio activo', default=True)

    prestamos = fields.One2many(
        'biblioteca.prestamo',
        'socio',
        string='Préstamos realizados',
        readonly=True
    )

    _sql_constraints = [
        ('dni_pk', 'unique(idDni)', 'El DNI ya está registrado.')
    ]

    @api.constrains('telefono', 'idDni', 'nombre', 'apellidos')
    def comprobacion_coincidencias(self):
        for rec in self:
            patronTelefono = re.compile(r'[0-9]{3}[-\s]?[0-9]{3}[-\s]?[0-9]{3}')
            patronDni      = re.compile(r'[0-9]{8}[A-Z]{1}')
            patronNombre   = re.compile(r'[a-zA-ZáéíóúÁÉÍÓÚñÑ ]+')
            if patronTelefono.search(rec.telefono) is None:
                raise exceptions.ValidationError(
                    'Número de teléfono erróneo, introduce XXXXXXXXX o XXX-XX-XX.')
            if patronDni.search(rec.idDni) is None:
                raise exceptions.ValidationError(
                    'DNI incorrecto, introduce 8 números más letra.')
            if patronNombre.search(rec.nombre) is None:
                raise exceptions.ValidationError(
                    'Nombre incorrecto, no admite números ni caracteres extraños.')
            if patronNombre.search(rec.apellidos) is None:
                raise exceptions.ValidationError(
                    'Apellidos incorrectos, no admite números ni caracteres extraños.')

    @api.onchange('idDni', 'nombre', 'apellidos')
    def _set_upper(self):
        if self.idDni:     self.idDni     = str(self.idDni).upper()
        if self.nombre:    self.nombre    = str(self.nombre).upper()
        if self.apellidos: self.apellidos = str(self.apellidos).upper()
