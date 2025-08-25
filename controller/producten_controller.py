from repository.facturen_repository import FacturenRepository
from repository.producten_repository import ProductenRepository

# Producten uitlezen door deze te mappen met couchdb
class ProductenController:

    def __init__(self, facturen_repo : FacturenRepository, producten_repo : ProductenRepository):
        self.__facturen_repo = facturen_repo
        self.__producten_repo = producten_repo

    def producten_uitlezen(self) -> None:
        print('de producten worden uitgelezen uit de facturen')

        if not self.__facturen_repo.has_view('_design/producten_uitlezen/alle_producten'):
            design_doc = {
                '_id': '_design/producten_uitlezen',
                'views': {
                    'alle_producten': {
                        'map': 'function(doc) { if (doc.producten && Array.isArray(doc.producten)) {doc.producten.forEach(function(p){ emit(p.productnummer, { productnummer: p.productnummer, omschrijving: p.omschrijving, prijs_per_stuk: p.prijs_per_stuk }); }); } }',
                    }
                }
            }

            # view opslaan met insert
            self.__facturen_repo.insert(design_doc)

        # haal de product data uit de view op
        producten = self.__facturen_repo.producten_uitlezen()

        # sla de product data op
        for product in producten:
            self.__producten_repo.insert(product['value'])

    def verwijder_goedkoopste_product(self) -> None:
        print('het goedkoopste product wordt opgezocht en verwijderd')

        self.__producten_repo.product_prijs_index_toevoegen()

        # haal het goedkoopste product op
        product = self.__producten_repo.goedkoopste_product_uitlezen()

        if product == None:
            return

        print('het goedkoopste product is {}'.format(product['omschrijving']))

        product_document_id = product['_id']
        product_revision_id = product['_rev']

        self.__producten_repo.delete(product_document_id, product_revision_id)

        print('het product met document_id \'{}\' is verwijderd'.format(product_document_id))

    def bereken_product_btw(self) -> None:
        print('de BTW voor alle producten wordt berekend')

        producten = self.__producten_repo.get_all()

        for product in producten:

            prijs_met_btw = round(product['prijs_per_stuk'] * 1.21, 2)

            product['prijs_per_stuk_met_btw'] = prijs_met_btw

            print('de prijs inclusief BTW van {} is € {}'.format(product['omschrijving'], prijs_met_btw))

            self.__producten_repo.update_product(
                id = product['_id'],
                rev = product['_rev'],
                data = product
            )

        print('alle producten zijn opgeslagen met de prijs inclusief BTW')




