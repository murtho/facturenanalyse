from pathlib import Path
from repository.facturen_repository import FacturenRepository

import json
import os

# Interactie met facturen
class FacturenController:

    def __init__(self, facturen_repo : FacturenRepository):
        self.__facturen_repo = facturen_repo

    def facturen_inlezen(self) -> None:
        print('de facturen worden ingelezen uit de json data bestanden')

        directory = 'data'
        bestanden = os.listdir(Path(directory))

        # lees alle bestanden uit de data map
        for bestand in bestanden:
            # controlleer of het een json bestand is
            if bestand.endswith('.json'):
                with open(directory + '/' + bestand, "r", encoding="utf-8") as jsonBestand:
                    jsonData = json.load(jsonBestand)

                    for factuur in jsonData['facturen']:
                        # sla de facturen op in de couchdb repository
                        self.__facturen_repo.insert(data = factuur)

            print('het bestand \'{}\' is ingelezen'.format(bestand))

        print('alle bestanden zijn ingelezen')



