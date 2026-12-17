try:
    from frappe.model.document import Document
except ImportError:
    class Document:
        pass


class KarigarOrder(Document):
    def validate(self):
        """Domain validation hook before saving Karigar Order."""
        pass
