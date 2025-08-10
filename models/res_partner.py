from odoo import api, fields, models


class ResPartner(models.Model):
    _inherit = "res.partner"

    def get_account_move_line_ids(self):
        posted_domain = ('parent_state', '=', "posted")
        # payable_domain = '&', ('account_id.account_type', '=',
        #                        'liability_payable'), ('account_id.non_trade', '=', False)
        # receivable_domain = '&', ('account_id.account_type', '=',
        #                           'asset_receivable'), ('account_id.non_trade', '=', False)
        
        extra_domain = ('display_type', 'not in',
                        ('line_section', 'line_note'))
        account_move_line_ids = self.env['account.move.line'].search(
            ['&', ('partner_id', '=', self.id),
             '&', posted_domain, extra_domain,
             '&', ('account_id.non_trade', '=', False),
             '|', ('account_id.account_type', '=', 'asset_receivable'), ('account_id.account_type', '=', 'liability_payable')],
            order='date asc')

        if account_move_line_ids:
            return account_move_line_ids
        else:
            return False
