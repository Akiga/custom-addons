from odoo import models, fields, api
from datetime import datetime

class TimeSheet(models.Model):
    _name = 'time.sheet'
    _description = 'Time Sheet'

    employee_id = fields.Many2one('hr.employee', string="Nhân viên", required=True)
    check_in = fields.Datetime(string="Giờ vào")
    check_out = fields.Datetime(string="Giờ ra")
    worked_hours = fields.Float(string="Số giờ làm", compute="_compute_worked_hours", store=True)

    @api.depends('check_in', 'check_out')
    def _compute_worked_hours(self):
        for rec in self:
            if rec.check_in and rec.check_out:
                delta = rec.check_out - rec.check_in
                rec.worked_hours = delta.total_seconds() / 3600.0
            else:
                rec.worked_hours = 0.0

    def action_check_in(self):
        """Lưu lại giờ hiện tại khi nhấn Check In"""
        self.check_in = fields.Datetime.now()

    def action_check_out(self):
        """Lưu lại giờ hiện tại khi nhấn Check Out"""
        self.check_out = fields.Datetime.now()
