class DocumentService:

    def __init__(
        self,
        model,
        customer_id,
        document_type,
        document_number
    ):
        self.model = model
        self.customer_id = customer_id
        self.document_type = document_type
        self.document_number = document_number


    def is_document_exist(self):

        document = self.model.query.filter_by(
            customer_id=self.customer_id,
            document=self.document_type
        ).first()

        if not document:
            return False , None

        return True , document

    def is_document_already_used(self):

        document = self.model.query.filter_by(
            document=self.document_type,
            document_number=self.document_number
        ).first()

        return document is not None