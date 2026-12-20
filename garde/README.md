# Table de garde par appellation

Durées de garde indicatives, en années après le millésime : `[début d'apogée, fin]`, par couleur
(R rouge, B blanc sec, Ro rosé, L liquoreux/moelleux/muté, E effervescent).

- Sources éditables : `sources/*.txt`, une ligne par appellation : `Nom|Pays|Région|R 4-12;B 2-6|alias,alias`.
- Génération : `python3 garde/build.py` écrit `boire-en-priorite/garde.json`, utilisé par la mini-app.
- Contenu : synthèse établie à partir de guides publics de millésimes et de garde et de connaissances œnologiques
  générales, pour un vin de bonne facture. Ce ne sont pas des données d'un guide particulier, et elles ne remplacent
  pas l'avis du producteur ni la dégustation.

Dans la mini-app, la règle est : échéance de la fiche du vin, sinon cette table (bonus de garde pour un grand cru
ou un premier cru), sinon une règle par type de vin réglable dans l'app.
