from repository.facturen_repository import FacturenRepository

# Omzet berekenen met behulp van een map reduce functie in couchdb
class TotaleOmzetController:

    def __init__(self, facturen_repo : FacturenRepository):
        self.__facturen_repo = facturen_repo

    def totale_omzet_uitlezen(self) -> None:
        print('de totale omzet wordt uitgelezen uit de facturen')

        if not self.__facturen_repo.has_view('_design/omzet_uitlezen/totale_omzet'):
            design_doc = {
                '_id': '_design/omzet_uitlezen',
                'views': {
                    'totale_omzet': {
                        'map': 'function(doc) { if(doc.totaalbedrag) { emit(null, doc.totaalbedrag); } }',
                        'reduce': '_sum',
                    }
                }
            }

            # views kunnen direct opgeslagen worden
            self.__facturen_repo.insert(design_doc)

        # haal de totale omzet ui de view op
        totale_omzet = self.__facturen_repo.totale_omzet_uitlezen() # TODO: call right function

        afgeronde_totale_omzet = format(totale_omzet, '.2f')

        # toon de totale omzet aan de gebruiker
        print('de totale omzet is € {}'.format(afgeronde_totale_omzet))