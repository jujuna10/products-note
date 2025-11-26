from odoo import models, fields, api
from odoo.exceptions import ValidationError


class ProductNotes(models.Model):
    _name = 'product.note'

    name = fields.Char(string='სახელი', required=True)
    product_id = fields.Many2one('product.product', string='პროდუქტი', required=True)
    note = fields.Char(string='შენიშვნა')
    date_created = fields.Datetime(string='Date Created', default=fields.Datetime.now)
    user_id = fields.Many2one('res.users', default=lambda self: self.env.user, string='მომხმარებელი')

    @api.constrains('name')
    def check_name(self):
        for rec in self:
            if len(rec.name) < 3:
                raise ValidationError('შენიშვნის სათაური უნდა შეიცავდეს მინიმუმ 3 სიმბოლოს!')


class ProductInherit(models.Model):
    _inherit = 'product.product'

    note_ids = fields.One2many('product.note', 'product_id', string='შენიშვნები')
    note_count = fields.Integer(compute='_compute_notes', string='რაოდენობა')

    @api.depends('note_ids')
    def _compute_notes(self):
        for rec in self:
            rec.note_count = len(rec.note_ids)

    def open_product_notes(self):
        return {
            'type': 'ir.actions.act_window',
            'name': 'Product Notes',
            'res_model': 'product.note',
            'view_mode': 'list,form',
            'domain': [('product_id', '=', self.id)],
            'context': {'default_product_id': self.id},
        }
