import sys
sys.path.append("./")
import numpy as np
from Fitting.abhaengigkeiten.fit import fit
from Fitting.abhaengigkeiten.punkte_mitteln import punkte_mitteln
from Fitting.abhaengigkeiten.daten_zentrieren import daten_zentrieren
from koordianten_transformationen.kart_zu_pol import kart_zu_pol
#from koordianten_transformationen.pol_zu_kart import pol_zu_kart rücktransformation ist nicht überflüddig
from Fitting.abhaengigkeiten.fit_pruefen import fit_pruefen
from Fitting.abhaengigkeiten.mittelpunkt_optimieren import mittelpunkt_optimieren
#
def fitschleife(array_liste):
    # counter zur erkennung welcher fit duchgeführt wird (erklärung unten)
    counter = 1
    # counter für gefundene Ellipsen
    gefundene_ellipsen = 0
    for array in array_liste:
        # grober Mittelpunkt zur Umrechnung in Polar
        gemittelter_startpunkt = punkte_mitteln(array)
        # Daten zentrieren
        zentriert1 = daten_zentrieren(array,gemittelter_startpunkt)
        # Koordinaten Transformation
        polar1 = kart_zu_pol(zentriert1[:,0],zentriert1[:,1])
        # erster Fit
        fit1 = fit(polar1,counter)
        # counter um ein erhöhen
        counter += 1
        # optimierung des Mittelpunktes
        optimierter_mittelpunkt = mittelpunkt_optimieren(arr_abweichungskurve=fit1[2],phi_arr=polar1[:,0])
        # erneutes zertrieren
        zentriert2 = daten_zentrieren(array,optimierter_mittelpunkt)
        # kartesisch in Polar
        polar2 = kart_zu_pol(zentriert2[:,0],zentriert2[:,1])
        # zweiter Fit mit übernommenen parametern des ersten Fits
        fit2 = fit(polar2,counter)
        # fit mit schwellenwerten überprüfen
        fit_abweichungen = fit_pruefen(fit2[1])
        if fit_abweichungen == True:
            gefundene_ellipsen += 1
        else:
            continue
    print('gefundene Ellipsen:',gefundene_ellipsen)
    return gefundene_ellipsen

'''
Variablen erklärung

counter : da der erste fit nur ein grober annäherungsfit ist
    sollen die parameter der erkannten ellipse erst beim zweiten genaueren
    fit aufgeschrieben werden. Der counter beginnt bei eins, womit
    gewährleistet wird, dass wenn der counter durch zwei teilbar ist,
    das programm sich im zweiten fit einer pixelgruppe befindet.

'''