# Ellipsenerkennung
Fast ellipse detection approach using least squares Fitting

Externe Bibliotheken: Numpy,Scipy,CV2,Matplotlib,Pillow

## Überblick

- Schritt 1: Bildbearbeitung
    - Eingabebild in graustufen
    - Canny-Edge-Filter auf graustufenbild anwenden --> 2D Kantenbild; Anmerkung: Korrekte Parameter für input Bild müssen Manuell ermittelt werden
- Schritt 2: Kanten des Bildes als zusammenhängende Strukturen (Konturen) speichern (inspiriert von Connected Componet Labeling)
    - konturen_bilden.py
- Schritt 3: Fitting
    - Da eine Ellipse in kartheischen Koordinaten nicht als Funktion beschrieben werden kann, erfolgt der fit in Polarkoordinaten
    - Genauerer Ablauf in fit_process.py --> fitting_loop()

## Funktionsweise der Variante von Connected-Component-Labeling

- nehme einen weißen Pixel aus dem Bild
- suche nach seinen bereits überprüften nachbarn
- wenn einer der bereits überprüften nachbarn ein Label hat, übernimmt der pixel das label
    - wenn sich das label beim nächsten nachbarpixel verändert werden alle pixel mit dem nachbarlabel zum eigenen label umgeschrieben
- wenn keiner der nachbarpixel ein label hat, bekommt er ein neues label

## Weitere Ideen

- implementation eines besseren Kantenerkennungsverfahren als Canny-Edge
- Erkennung von überlappenden Ellipsen
