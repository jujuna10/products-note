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
