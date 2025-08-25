# Case

Gegeven zijn drie JSON bestanden met informatie over facturen. Iedere JSON bevat
gegevens over meerdere facturen. Iedere factuur bestaat uit een factuurnummer, een
factuurdatum, gegevens van de klant, gegevens van de verkoper, de gekochte producten en
het totaalbedrag van de factuur.

De opdracht is om een Python / CouchDB applicatie te maken die deze JSON bestanden
inleest, de producten er uit haalt en deze wegschrijft in een aparte CouchDB database.

De eerste stap is om de drie JSON bestanden in Python in te lezen en weg te schrijven naar
de facturen database.

De tweede stap is om alle producten uit de factuurgegevens te halen en deze in een eigen
producten database op te slaan. Gebruik een MapReduce functie (CouchDB view) om de
producten uit de factuurgegevens te halen. Het resultaat van deze actie is een producten
database, die voor ieder product een document met productgegevens bevat.

De derde stap is het berekenen van de totale omzet met een MapReduce functie en toon
vervolgens de totale omzet van alle facturen.

In de vierde stap zoek je het goedkoopste product uit de producten database en verwijder je
die uit de producten database.

Tot slot bereken voor de overgebleven producten per product de prijs inclusief BTW en
update je de product documenten zodat de prijs inclusief BTW ook in alle product
documenten opgeslagen is.