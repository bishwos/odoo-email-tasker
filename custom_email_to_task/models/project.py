from odoo import models, fields, api


class Project(models.Model):
    _inherit = 'project.project'

    enable_customer_email_tasks = fields.Boolean(
        string='Enable Customer Email Tasks',
        help='When enabled, creates tasks from emails sent by the project\'s customer'
    )
    filtered_words = fields.Text(
        string='Filtered Words',
        help='Comma-separated list of words. Emails containing these words will create tasks in the Main project'
    )
    main_project_id = fields.Many2one(
        'project.project',
        string='Main Project',
        help='Project where filtered emails will create tasks'
    )
