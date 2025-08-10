from odoo import api, fields, models


class AccountMoveLine(models.Model):
    _inherit = 'account.move.line'

    amount_aggregate_residual = fields.Monetary(
        string='Aggregate Residual Amount',
        currency_field='company_currency_id',
        compute='_compute_amount_aggregate_residual'
    )
    company_currency_id = fields.Many2one(
        string='Company Currency',
        related='move_id.company_currency_id', readonly=True, store=True, precompute=True,
    )

    def get_account_move_line_ids(self):
        posted_domain = ('parent_state', '=', "posted")
        extra_domain = ('display_type', 'not in',
                        ('line_section', 'line_note'))
        account_move_line_ids = self.env['account.move.line'].search(
            ['&', ('partner_id', '=', self.partner_id.id),
             '&', posted_domain, extra_domain,
             '&', ('account_id.non_trade', '=', False),
             '|', ('account_id.account_type', '=', 'asset_receivable'), ('account_id.account_type', '=', 'liability_payable')],
            order='date asc')

        if account_move_line_ids:
            return account_move_line_ids
        else:
            return False

    @api.depends('debit', 'credit', 'amount_currency', 'account_id', 'currency_id', 'company_id',
                 'matched_debit_ids', 'matched_credit_ids')
    def _compute_amount_aggregate_residual(self):
        residual = 0
        account_move_line_ids = self.get_account_move_line_ids()
        for i in range(len(account_move_line_ids)):
            residual = 0
            for i in range(len(account_move_line_ids)):
                data = account_move_line_ids[i]
                for rec in data:
                    residual += rec.debit - rec.credit
                account_move_line_ids[i].amount_aggregate_residual = residual
