'''
Beim Fit wird die scipy.optimize.curve_fit verwendet
um die besten Ellipsenparameter die zu den Daten passen zu
bestimmen
'''
# Externe abhängigkeiten
import sys
sys.path.append("./")

# korrigierte version vom 20.12.26
from scipy.optimize import curve_fit
from Fitting.abhaengigkeiten.ellipsengleichung import ellipsengleichung
import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path

def fit(array_polar,counter):
    # pfad zur speicherdatei
    basis_pfad = Path(__file__).parent
    dateipfad1 = basis_pfad / 'erkannteEllipsen.txt'
    rotation = 0
    while True:
        try:
            # Initial Guess
            initial_guess = [0.5,np.min(array_polar[:,1]),rotation]
            # Fit
            params, covariance = curve_fit(ellipsengleichung, array_polar[:,0], array_polar[:,1], p0=initial_guess,bounds=[(0,0,-np.inf), (0.9999999, np.inf, 200)],nan_policy='omit')#method='trf') # phi,r
            # wenn das programm im zweiten fit ist
            if True and counter % 2 == 0:
                # in datei schreiben
                with open(dateipfad1,"a") as c:
                    c.write(f"{params[0]}\n")
                break
            else:
                break
        except (RuntimeError) as e:
            # wenn fit fehlgeschlagen rotationsschätzung anpassen
            if rotation < 360:
                rotation += 1
            # wenn fehler und rotation größer als ... NaN als endergebnis speichern
            elif rotation >= 360:
                with open(dateipfad1, "a") as f:
                    print('fit misslungen')
                    f.write(f"{np.nan}\n")
                break
    # datenpunkte des Fittes speichern (nur fürs plotten wichtig)
    fit_datenpunkte = ellipsengleichung(array_polar[:,0],*params)
    print('initial guess: ', initial_guess)
    # exzentrizitaet für den print
    exzentrizitaet = np.sqrt(params[1]**2-params[2]**2)/ params[1]
    # Abweichungskurve zur Bestimmung des wharen mittelpunktes bestimmen
    arr_abweichungskurve = np.ones_like(array_polar[:,0])
    for k in range(arr_abweichungskurve.size):
        arr_abweichungskurve[k] = ellipsengleichung(array_polar[:,0][k],*params) - array_polar[:,1][k]
    # Plotten
    plt.scatter(array_polar[:,0],array_polar[:,1])
    plt.scatter(array_polar[:,0],arr_abweichungskurve, color='r')
    plt.scatter(array_polar[:,0],fit_datenpunkte, color='g')
    plt.scatter(array_polar[:,0],ellipsengleichung(array_polar[:,0],*initial_guess),color='orange')
    plt.xlabel('phi (Winkel)')
    plt.ylabel('r (Abstand)')
    plt.show()
    #
    array_polar_phi = array_polar[:,0]
    return params, covariance, arr_abweichungskurve, exzentrizitaet,fit_datenpunkte, array_polar_phi
