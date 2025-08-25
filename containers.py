from dependency_injector import containers, providers

from config.couch_config import CouchConfig
from connections.couch_connection import CouchConnection
from repository.facturen_repository import FacturenRepository
from repository.producten_repository import ProductenRepository
from controller.facturen_controller import FacturenController
from controller.producten_controller import ProductenController
from controller.totale_omzet_controller import TotaleOmzetController

# Container class legt de afhankelijkheden vast binnen de applicatie
# Afhankelijke classes worden met dependency injection voorzien
class Container(containers.DeclarativeContainer):

    couch_config = providers.Factory(CouchConfig)
    couch_connection = providers.Factory(CouchConnection, config=couch_config)

    facturen_repo = providers.Factory(FacturenRepository, couch_connection=couch_connection)
    producten_repo = providers.Factory(ProductenRepository, couch_connection=couch_connection)

    facturen_controller = providers.Factory(FacturenController, facturen_repo=facturen_repo)
    producten_controller = providers.Factory(ProductenController, facturen_repo=facturen_repo, producten_repo=producten_repo)
    totale_omzet_controller = providers.Factory(TotaleOmzetController, facturen_repo=facturen_repo)