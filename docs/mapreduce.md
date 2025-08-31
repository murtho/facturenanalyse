# Mapreduce

De onderstaande map functie is toegepast ten behoeve van het uitlezen van product gegevens uit de facturen database

```javascript
design_doc = {
    '_id': '_design/producten_uitlezen',
    'views': {
        'alle_producten': {
            'map': 'function(doc) { if (doc.producten && Array.isArray(doc.producten)) {doc.producten.forEach(function(p){ emit(p.productnummer, { productnummer: p.productnummer, omschrijving: p.omschrijving, prijs_per_stuk: p.prijs_per_stuk }); }); } }',
        }
    }
}
```

De map functie wordt als javascript uitgevoerd:
```javascript
function(doc) { 
	if (doc.producten && Array.isArray(doc.producten)) {
		doc.producten.forEach(
			function(p){ 
				emit(p.productnummer, { 
					productnummer: p.productnummer, 
					omschrijving: p.omschrijving, 
					prijs_per_stuk: p.prijs_per_stuk
				});
			}
		); 
	}	
}
```


Daarnaast wordt een map en reduce functie gebruikt voor het uitlezen van de omzet

```javascript

design_doc = {
  "_id": "_design/omzet_uitlezen",
  "views": {
    "totale_omzet": {
      "map": "function(doc) { if(doc.totaalbedrag) { emit(null, doc.totaalbedrag); } }",
      "reduce": "_sum"
    }
  }
}
```

De map functie wordt als javascript uitgevoerd:
```javascript
function(doc) { 
	if(doc.totaalbedrag) { 
		emit(null, doc.totaalbedrag); 
	} 
}
```
