from odoo import models, fields

class TimeSheetReport(models.Model):
    _name = 'time.sheet.report'
    _description = 'Báo cáo tổng giờ làm'
    _auto = False   # <--- rất quan trọng, báo cho Odoo đây là SQL View, không phải bảng thường

    employee_id = fields.Many2one('hr.employee', string="Nhân viên")
    month = fields.Char(string="Tháng")
    total_hours = fields.Float(string="Tổng giờ làm")

    def init(self):
        self.env.cr.execute("""
            CREATE OR REPLACE VIEW time_sheet_report AS (
                SELECT
                    MIN(ts.id) AS id,                                -- cần một id duy nhất
                    ts.employee_id,
                    TO_CHAR(ts.check_in, 'YYYY-MM') AS month,        -- lấy theo tháng
                    SUM(ts.worked_hours) AS total_hours
                FROM time_sheet ts
                GROUP BY ts.employee_id, TO_CHAR(ts.check_in, 'YYYY-MM')
            )
        """)