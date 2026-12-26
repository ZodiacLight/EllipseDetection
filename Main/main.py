import sys
sys.path.append("./")
import numpy as np
# Bildaufbereitung
from Bildbearbeitung.graustufenumwandlung import graustufenumwandlung
from Bildbearbeitung.canny_edge import canny_edge
from Konturen_bilden.konturen_bilden import array_iterator
from Fitting.fit_process import fitting_loop

def konturen_in_liste(gelabeltes_bild):
    # liste zum speichern der Arrays
    label_liste = []
    for i in range(1,int(np.max(gelabeltes_bild))+1):
        indizes = np.argwhere(np.isin(gelabeltes_bild, i))
        if indizes.size == 0:
            continue
        label_liste.append(np.array(indizes))
    return label_liste

def main():
    # Bildpfad
    pfad = ""
    # canny bild
    canny_bild = canny_edge(graustufenumwandlung(pfad))
    # Konturen finden
    konturen_array = array_iterator(canny_bild)
    # Konturen in eine Liste schreiben und an die Fitschleife übergeben
    fitting = fitting_loop(konturen_in_liste(konturen_array))
    return 0

main()