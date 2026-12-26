import sys
sys.path.append("./")
from pathlib import Path
#
import numpy as np
from scipy.optimize import curve_fit
from Koordinatentransformationen.pol_zu_kart import pol_zu_kart
from Koordinatentransformationen.kart_zu_pol import kart_zu_pol

# Ellipsengleichung zur Berechnung der Ellipsen-Parameter in Polarkoordinaten.
def ellipsengleichung(phi,e,b,c):
    return b/np.sqrt(1-e**2*np.cos(phi+c)**2)

# einfacher fit mittels scipy.optimize.curve_fit()
def fit(array_polar,counter):
    # pfad zur datei, in der die ellipsenparameter separat gespeichert werden
    # pfad zur speicherdatei
    basis_pfad = Path(__file__).parent
    dateipfad1 = basis_pfad / 'erkannteEllipsen.txt'
    # Rotations-Parameter. Wenn der Fit misslingt liegt es meist hieran, da keine anfangsschätzung des parameters gemacht wird
    rotation = 0
    #
    while rotation <= 360:
        try:
            # Inital Guess
            initial_guess = [0.5,np.min(array_polar[:,1]),rotation]
            # Fit
            params, covariance = curve_fit(ellipsengleichung, array_polar[:,0], array_polar[:,1], p0=initial_guess,bounds=[(0,0,-np.inf), (0.9999999, np.inf, 200)],nan_policy='omit')
            break
        except (RuntimeError) as e:
            rotation += 1
    # wenn das Programm im zweiten fit ist
    if counter % 2 == 0:
        # in datei schreiben
        with open(dateipfad1,"a") as c:
            c.write(f"{params}\n")

    # Abweichungskurve zur Bestimmung des wharen mittelpunktes
    arr_abweichungskurve = np.ones_like(array_polar[:,0])
    for k in range(arr_abweichungskurve.size):
        arr_abweichungskurve[k] = ellipsengleichung(array_polar[:,0][k],*params) - array_polar[:,1][k]

    # exzentrizitaet für den print
    exzentrizitaet = np.sqrt(params[1]**2-params[2]**2)/ params[1]
    # datenpunkte des Fittes speichern (nur fürs plotten wichtig)
    fit_datenpunkte = ellipsengleichung(array_polar[:,0],*params)
    #
    array_polar_phi = array_polar[:,0]
    return params, covariance, arr_abweichungskurve, exzentrizitaet,fit_datenpunkte, array_polar_phi

# mittel der x und y koordinaten des eingabe arrays berechnen für eine grobe mittelpunkt-afangsschätzung der Ellipse
def start_mittelpunkt(array):
    arr = np.asarray(array, dtype=float)
    if arr.size == 0:
        return np.zeros((1, 2), dtype=float)
    # mittel von y und x werten nehmen
    mittel = np.mean(arr, axis=0)
    return mittel.reshape(1, 2)

# datenpunkte um den mittelpunkt zentrieren
def daten_zentrieren(daten,mittelpunkt):
    print('der input mittelpunkt fürs zentrieren hat eine shape von:',mittelpunkt.shape)
    print('die input daten fürs zentrieren haben eine shape von:',daten.shape)
    verschobene_datenpunkte_arr = np.ones_like(daten)
    verschobene_datenpunkte_arr[:,0] = daten[:,0] - mittelpunkt[0,0] # x
    verschobene_datenpunkte_arr[:,1] = daten[:,1] - mittelpunkt[0,1] # y
    print('zetrierung abgschlossen')
    return verschobene_datenpunkte_arr

# Bei der optimierung des Mittelpunktes wird der Median aller Abweichungen als optimierterer Mittelpunkt angenommen
def mittelpunkt_optimieren(arr_abweichungskurve,phi_arr):
    # array aufsteigend sortieren
    abweichungskurve_sortiert = np.sort(arr_abweichungskurve)
    phi_sortiert = np.sort(phi_arr)
    # median berechen
    abweichungskurve_median = np.median(abweichungskurve_sortiert)
    phi_median = np.median(phi_sortiert)
    #
    optimierter_mittelpunkt = phi_median,abweichungskurve_median
    return np.array(optimierter_mittelpunkt).reshape(1,2)

# mittels einer covariantzmatrix die gefitteten parameter validieren.
# Es wurden noch keine tests zur bestimmung der toleranz vorgenommen.
def fit_pruefen(fehler):
    # Standartabweichung berechnen
    abweichung = np.sqrt(np.diag(fehler))
    # schwellwert definieren
    schwellwert = np.array([12,12,12]) # exzentrizität,kleine Halbachse,Rotation
    # loop
    k = 0
    grosse_abweichung = False
    for i in abweichung:
        if k > abweichung.size:
            break
        if i > schwellwert[k]:
            grosse_abweichung = True
        k += 1
    if grosse_abweichung == False:
        return True
    else:
        return False
    

# loop
def fitting_loop(array_konturen_liste): # liste mit einzelnen arrays von jeweils einer kontur
    # counter zur erkennung welcher fit duchgeführt wird (erklärung unten)
    counter = 1
    # counter für gefundene Ellipsen
    gefundene_ellipsen = 0
    # loop
    for array in array_konturen_liste:
        # grober Mittelpunkt zur Umrechnung in Polar
        gemittelter_startpunkt = start_mittelpunkt(array)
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