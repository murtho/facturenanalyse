from connections.couch_connection import CouchConnection

# Class voor interactie met de producten database
class ProductenRepository:
    PRODUCTEN_REPOSITORY = 'producten'

    def __init__(self, couch_connection: CouchConnection):
        self.__couch_connection = couch_connection

    # voeg een nieuw product toe aan de database
    def insert(self, data: dict) -> str:
        return self.__couch_connection.insert_document(
            db_name = self.PRODUCTEN_REPOSITORY,
            data = data
        )

    # haal alle producten op uit de database
    def get_all(self) -> list:
        return self.__couch_connection.get_all_documents(
            db_name = self.PRODUCTEN_REPOSITORY
        )

    # zoek een specifiek product in de database op
    def get_by_id(self, id: str) -> dict | None:
        return self.__couch_connection.get_document(
            db_name = self.PRODUCTEN_REPOSITORY,
            document_id = id
        )

    # controlleer of een view aanwezig is
    def has_view(self, view_name: str) -> bool:
        return view_name in self.__couch_connection.get_views(
            db_name = self.PRODUCTEN_REPOSITORY
        )

    # verwijder een document
    def delete(self, id: str, rev: str) -> None:
        return self.__couch_connection.delete_document(
            db_name = self.PRODUCTEN_REPOSITORY,
            document_id = id,
            revision_id = rev
        )

    # zoek het goedkoopste product op
    def goedkoopste_product_uitlezen(self) -> dict | None:

        result = self.__couch_connection.find_document(
            db_name = self.PRODUCTEN_REPOSITORY,
            data = {
                'selector': {},
                'fields': ['_id', '_rev', 'productnummer', 'omschrijving', 'prijs_per_stuk'],
                'sort': [{'prijs_per_stuk': 'asc'}],
                'limit': 1,
            },
        )

        if not result:
            return None

        return next(iter(result))

    # voeg de zoekindex voor 'prijs_per_stuk' toe aan de product database
    def product_prijs_index_toevoegen(self) -> None:

        self.__couch_connection.index_document(
            db_name = self.PRODUCTEN_REPOSITORY,
            data = {
                'index': {
                    'fields': ['prijs_per_stuk']
                },
                'name': 'by_prijs_per_stuk',
                'type': 'json'
            }
        )

    # werk een bestaand product bij in de database
    def update_product(self, id: str, rev: str, data: dict) -> None:

        self.__couch_connection.update_document(
            db_name = self.PRODUCTEN_REPOSITORY,
            document_id = id,
            revision_id = rev,
            data = data
        )