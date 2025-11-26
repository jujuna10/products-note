from odoo import models, fields, api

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
