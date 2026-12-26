import sys
sys.path.append("./")
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap

# konturen_bilden

# plotten: grundidee alter code neue umsetzung durch gemini 
def plotting(label_array):
    # 1. Eindeutige Label-Werte (> 0) bestimmen
    unique_values = np.unique(label_array)
    unique_values = unique_values[unique_values > 0]
    num_labels = len(unique_values)

    # Kopie für die gemappten Label-IDs anlegen
    mapped_labels = np.zeros_like(label_array, dtype=np.int32)

    if num_labels == 0:
        plt.figure(figsize=(6, 6))
        plt.imshow(mapped_labels, cmap="gray", vmin=0, vmax=1)
        plt.title("Gelabelte Konturen (keine Labels gefunden)")
        plt.xlabel("Pixel (x)")
        plt.ylabel("Pixel (y)")
        plt.show()
        return mapped_labels

    # 2. Lückenlos auf 1..num_labels abbilden
    compact_labels = np.zeros_like(label_array, dtype=np.int32)
    for u_new, u_old in enumerate(unique_values, start=1):
        compact_labels[label_array == u_old] = u_new

    # 3. Zufällige Reihenfolge der Label-IDs 1..num_labels für bunte Nachbarfarben
    shuffled_ids = np.random.permutation(np.arange(1, num_labels + 1))
    for original_id, random_id in enumerate(shuffled_ids, start=1):
        mapped_labels[compact_labels == original_id] = random_id

    # 4. Diskrete Colormap: Index 0 = Dunkelgrau (Hintergrund), 1..K = Farben
    base_cmap = plt.get_cmap("prism", num_labels)
    colors = np.vstack((
        [0.13, 0.13, 0.13, 1.0],
        base_cmap(np.arange(num_labels)),
    ))
    custom_cmap = ListedColormap(colors)

    # 5. Plotten
    plt.figure(figsize=(6, 6))
    plt.imshow(mapped_labels, cmap=custom_cmap, vmin=0, vmax=num_labels)
    plt.title("Gelabelte Konturen")
    plt.xlabel("Pixel (x)")
    plt.ylabel("Pixel (y)")
    plt.show()

    return mapped_labels


# pixel auf weitere nachbarpixel überprüfen
def pixel_labeling(label_array_temp, aktueller_pixel, pixel_label_temp): # aktueller_pixel = zu überprüfender pixel aus array_iterator()
    # genauere Erklärung im README.md

    # Variablen, Arrays und Listen
    label_switch_counter = 0 # wenn >= 1 werden alle pixel mit dem gleichen label des nachbarpixels zum eigenen label verändert
    pixel_range = [[0,-1],[-1,-1],[-1,0],[-1,+1]] # pixel range, die für den aktuellen Pixel überprüft wird


    for idx in pixel_range:
        try:
            if label_array_temp[aktueller_pixel[0]+idx[0],aktueller_pixel[1]+idx[1]] != 0: # wenn einer der bereits überprüften nachbarpixel weiß ist, bzw. ein Label hat
                # wenn das label zum wiederholten mal geändert werden muss
                if label_switch_counter >= 1 and label_array_temp[aktueller_pixel[0]+idx[0],aktueller_pixel[1]+idx[1]] != label_array_temp[aktueller_pixel[0],aktueller_pixel[1]]:
                    print("Label-Verschmelzung: ",label_array_temp[aktueller_pixel[0]+idx[0],aktueller_pixel[1]+idx[1]], "-->",label_array_temp[aktueller_pixel[0],aktueller_pixel[1]])
                    # label für alle pixel mti dem label des nacharpixels ändern
                    label_array_temp[np.where(label_array_temp == label_array_temp[aktueller_pixel[0]+idx[0],aktueller_pixel[1]+idx[1]])] = label_array_temp[aktueller_pixel[0],aktueller_pixel[1]]
                    label_switch_counter += 1
                    continue
                label_array_temp[aktueller_pixel[0],aktueller_pixel[1]] = label_array_temp[aktueller_pixel[0]+idx[0],aktueller_pixel[1]+idx[1]]
                label_switch_counter += 1

        # wenn die überprüfung der pixel außerhalb des bild liegt
        except IndexError as e:
            continue
    # wenn der aktuelle pixel kein label bekommen hat, wird ein neues vergeben
    if label_array_temp[aktueller_pixel[0],aktueller_pixel[1]] == 0:
        label_array_temp[aktueller_pixel[0],aktueller_pixel[1]] = pixel_label_temp
        pixel_label_temp += 1
    
    # return
    return label_array_temp,pixel_label_temp

# über das bild iterieren
def array_iterator(cannybild_array):
    # neues pixel label was vergeben wird wenn kein bisheriges übernommen werden kann (anfang neuer kontur)
    pixel_label = 1
    # array mit der größe des input-bildes zum speichern der pixel-label
    label_array = np.zeros_like(cannybild_array)
    # bild hoehe und breite bestimmen
    bild_zeilen, bild_spalten = cannybild_array.shape
    # über jede spalte jeder zeile iterieren
    for y in range(bild_zeilen):
        for x in range(bild_spalten):
            # jede zeile ohne einen kantenpixel (weiß) überspringen
            if np.all(cannybild_array[y,:] == 0):
                continue
            # wenn der pixel weiß ist
            if cannybild_array[y,x] != 0:
                label_array,pixel_label = pixel_labeling(label_array_temp=label_array,aktueller_pixel=[y,x],pixel_label_temp=pixel_label)
            else:
                continue
    unique_values = np.unique(label_array)
    unique_values = unique_values[unique_values > 0]
    print("Es wurden: ",len(unique_values)," Konturen gefunden!")
    return label_array
    


# Zum Testen

'''
from Bildbearbeitung.graustufenumwandlung import graustufenumwandlung
from Bildbearbeitung.canny_edge import canny_edge
pfad = r''

plotting(array_iterator(cannybild_array=canny_edge(graustufenumwandlung(pfad))))
'''