from odoo import api, fields, models

class PurchaseOrder(models.Model):
    _inherit = "purchase.order"

    shopping_it_rate = fields.Float()

    def write(self, vals):
        res = super(PurchaseOrder, self).write(vals)
        if 'shopping_it_rate' in vals:
            for order in self:
                # Actualizar la tasa de cambio en los pickings relacionados
                pickings = self.env['stock.picking'].search([('origin', '=', order.name)])
                pickings.write({'shopping_it_rate': vals['shopping_it_rate']})
        return res
    
class StockPicking(models.Model):
    _inherit = "stock.picking"

    shopping_it_rate = fields.Float()