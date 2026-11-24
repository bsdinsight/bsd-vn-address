# -*- coding: utf-8 -*-
from odoo import api, fields, models


class ResPartner(models.Model):
    _inherit = 'res.partner'

    country_id = fields.Many2one(
        'res.country',
        default=lambda self: self.env.ref('base.vn', raise_if_not_found=False))
    vn_ward_id = fields.Many2one(
        'frm.vn.ward', string='Phường / Xã',
        domain="[('state_id', '=?', state_id)]",
        help='Đơn vị hành chính cấp xã (cải cách 2025). Lọc theo Tỉnh/Thành phố đã chọn.')

    @api.onchange('state_id')
    def _onchange_state_clear_ward(self):
        if self.vn_ward_id and self.vn_ward_id.state_id != self.state_id:
            self.vn_ward_id = False


class ResCompany(models.Model):
    _inherit = 'res.company'

    vn_ward_id = fields.Many2one(
        'frm.vn.ward', string='Phường / Xã', compute='_compute_vn_ward_id', inverse='_inverse_vn_ward_id',
        domain="[('state_id', '=?', state_id)]")

    def _compute_vn_ward_id(self):
        for c in self:
            c.vn_ward_id = c.partner_id.vn_ward_id

    def _inverse_vn_ward_id(self):
        for c in self:
            c.partner_id.vn_ward_id = c.vn_ward_id

    @api.onchange('state_id')
    def _onchange_state_clear_ward(self):
        if self.vn_ward_id and self.vn_ward_id.state_id != self.state_id:
            self.vn_ward_id = False
