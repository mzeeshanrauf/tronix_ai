import frappe
from frappe.model.document import Document


class TronixAISettings(Document):
    def validate(self):
        if self.max_tokens and (self.max_tokens < 100 or self.max_tokens > 4096):
            frappe.throw("Max tokens must be between 100 and 4096.")
