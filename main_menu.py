from containers import Container

# Interactie met de gebruiker in het hoofd menu
class MainMenu:

    def __init__(self):
        pass

    # Toon het menu
    def display_menu(self) -> None:
        print('Hoofd Menu')
        print('[1] facturen inlezen')
        print('[2] producten uitlezen')
        print('[3] totale omzet uitlezen')
        print('[4] goedkoopste product verwijderen')
        print('[5] product btw berekenen')
        print('[6] programma beëindigen')
        print('')
        choice = int(input('Welke actie wil je uitvoeren?'))
        self.__handle_menu_choice(choice)

    # handel de keuze van de gebruiker af
    def __handle_menu_choice(self, choice) -> None:
        match choice:
            case 1:
                self.__facturen_inlezen()
            case 2:
                self.__producten_uitlezen()
            case 3:
                self.__totale_omzet_uitlezen()
            case 4:
                self.__goedkoopste_product_verwijderen()
            case 5:
                self.__product_btw_berekenen()
            case 6:
                exit()
            case _:
                choice = int(input('Onbekende optie. Probeer opnieuw.'))
                self.__handle_menu_choice(choice)

    def __facturen_inlezen(self) -> None:
        container = Container()
        container.facturen_controller().facturen_inlezen()
        self.__return_to_menu()

    def __producten_uitlezen(self) -> None:
        container = Container()
        container.producten_controller().producten_uitlezen()
        self.__return_to_menu()

    def __totale_omzet_uitlezen(self) -> None:
        container = Container()
        container.totale_omzet_controller().totale_omzet_uitlezen()
        self.__return_to_menu()

    def __goedkoopste_product_verwijderen(self) -> None:
        container = Container()
        container.producten_controller().verwijder_goedkoopste_product()
        self.__return_to_menu()

    def __product_btw_berekenen(self) -> None:
        container = Container()
        container.producten_controller().bereken_product_btw()
        self.__return_to_menu()

    # Vraag of de gebruiker terug wil naar het menu
    def __return_to_menu(self) -> None:
        answer = input('Wilt u terug naar het menu? (j/n)')

        if answer == 'j':
            self.display_menu()
        else:
            exit()