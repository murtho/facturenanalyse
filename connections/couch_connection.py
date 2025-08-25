from config.couch_config import CouchConfig

import couchdb

# Class die de verbinding met Couch instantie vastlegt
class CouchConnection:

    def __init__(self, config : CouchConfig):
        self.config = config.get_dictionary()
        self.connection = None
        self.connectionUrl = config.get_url()

    def _connect(self):
        if not self.connection:
            self.connection = couchdb.Server(url=self.connectionUrl)
        try:
            _ = self.connection.version()
        except Exception as e:
            raise ConnectionError(f"Kan geen verbinding maken met CouchDB: {e}")

    def _get_or_create_db(self, db_name: str):
        self._connect()
        if db_name in self.connection:
            return self.connection[db_name]
        else:
            return self.connection.create(db_name)

    # voeg een document to aan de database
    def insert_document(self, db_name: str, data: dict):
        db = self._get_or_create_db(db_name)
        document_id, document_revision = db.save(data)
        return document_id, document_revision

    # update een document in de database
    def update_document(self, db_name: str, document_id: str, revision_id: str, data: dict):
        db = self._get_or_create_db(db_name)
        db.save(data)

    # vind een document in de database
    def find_document(self, db_name: str, data: dict) -> list:
        db = self._get_or_create_db(db_name)
        return db.find(data)

    # voeg een index toe aan de database
    def index_document(self, db_name: str, data: dict) -> None:
        db = self._get_or_create_db(db_name)
        return db.resource.post('_index', data)

    # haal een specifiek document op uit de database
    def get_document(self, db_name: str, document_id: str) -> dict | None:
        db = self._get_or_create_db(db_name)
        try:
            return db[document_id]
        except couchdb.http.ResourceNotFound:
            return None

    # haal alle documenten op uit de database met uitzondering van '_design/' documenten
    def get_all_documents(self, db_name: str) -> list:
        db = self._get_or_create_db(db_name)
        return [db[doc_id] for doc_id in db if not doc_id.startswith("_design/")]

    # haal alle documenten op uit de view van een database
    def get_documents_from_view(self, db_name: str, view_name: str, reduce: bool = False) -> list:
        db = self._get_or_create_db(db_name)
        return db.view(view_name, reduce = reduce)

    # verwijder een specifiek document uit de database
    def delete_document(self, db_name: str, document_id: str, revision_id: str) -> None:
        db = self._get_or_create_db(db_name)
        db.delete({
            '_id': document_id,
            '_rev': revision_id
        })

    # haal alle views op uit de database
    def get_views(self, db_name: str) -> list:
        db = self._get_or_create_db(db_name)

        views = []

        for doc_id in db:
            if doc_id.startswith("_design/"):
                design_doc = db[doc_id]

                for view_name in design_doc.get("views", {}):
                    views.append('{}/{}'.format(doc_id, view_name))

        return views
