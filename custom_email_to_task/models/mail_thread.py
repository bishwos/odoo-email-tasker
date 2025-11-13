from odoo import models, api
import re


class MailThread(models.AbstractModel):
    _inherit = 'mail.thread'

    @api.model
    def message_route(self, message, message_dict, model=None, thread_id=None, custom_values=None):
        if model == 'project.project':
            project = self.env['project.project'].browse(thread_id)
            if project.enable_customer_email_tasks and message_dict.get('email_from'):
                # Extract email from email_from field
                email_pattern = r'[\w\.-]+@[\w\.-]+'
                sender_email = re.findall(email_pattern, message_dict['email_from'])[0]

                # Check if sender is the project's customer
                if project.partner_id.email == sender_email:
                    # Check for filtered words
                    if project.filtered_words:
                        filtered_words = [word.strip().lower() for word in project.filtered_words.split(',')]
                        email_body = (message_dict.get('body', '') or '').lower()
                        email_subject = (message_dict.get('subject', '') or '').lower()

                        for word in filtered_words:
                            if word in email_body or word in email_subject:
                                if project.main_project_id:
                                    # Create task in main project
                                    self.env['project.task'].create({
                                        'name': message_dict.get('subject', 'Email Task'),
                                        'project_id': project.main_project_id.id,
                                        'description': message_dict.get('body'),
                                        'partner_id': project.partner_id.id,
                                    })
                                    return []

                    # Create task in current project
                    self.env['project.task'].create({
                        'name': message_dict.get('subject', 'Email Task'),
                        'project_id': project.id,
                        'description': message_dict.get('body'),
                        'partner_id': project.partner_id.id,
                    })
                    return []

        return super().message_route(message, message_dict, model=model, thread_id=thread_id,
                                     custom_values=custom_values)
