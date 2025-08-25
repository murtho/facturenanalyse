from connections.couch_connection import CouchConnection

# Class voor interactie met de facturen database
class FacturenRepository:
    FACTUREN_REPOSITORY = 'facturen'

    def __init__(self, couch_connection: CouchConnection):
        self.__couch_connection = couch_connection

    # voeg een nieuwe factuur toe aan de database
    def insert(self, data: dict) -> str:
        return self.__couch_connection.insert_document(
            db_name = self.FACTUREN_REPOSITORY,
            data = data
        )

    # haal alle facturen op uit de database
    def get_all(self) -> list:
        return self.__couch_connection.get_all_documents(
            db_name = self.FACTUREN_REPOSITORY
        )

    # zoek een specifieke factuur in de database op
    def get_by_id(self, id: str) -> dict | None:
        return self.__couch_connection.get_document(
            db_name = self.FACTUREN_REPOSITORY,
            document_id = id
        )

    # controlleer of een view aanwezig is
    def has_view(self, view_name: str) -> bool:
        return view_name in self.__couch_connection.get_views(
            db_name = self.FACTUREN_REPOSITORY
        )

    # lees alle producten uit de facturen
    def producten_uitlezen(self) -> list:
        return self.__couch_connection.get_documents_from_view(
            db_name = self.FACTUREN_REPOSITORY,
            view_name = 'producten_uitlezen/alle_producten'
        )

    # haal de totale omzet op uit de facturen met behulp van een mapreduce functie
    def totale_omzet_uitlezen(self) -> float | None:
        result = self.__couch_connection.get_documents_from_view(
            db_name = self.FACTUREN_REPOSITORY,
            view_name = 'omzet_uitlezen/totale_omzet',
            reduce = True
        )

        for row in result:
            return row.value

        return None
