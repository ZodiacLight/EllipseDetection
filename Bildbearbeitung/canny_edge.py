import sys
sys.path.append("./")

import matplotlib.pyplot as plt
from scipy.ndimage import median_filter
import cv2

def canny_edge(graubild_array): # eingabe: graustufenbild als np.array
    # medianbild filtergröße
    filter_size = 5
    # medianbild erstellen
    medianbild_array = median_filter(graubild_array,size=filter_size)
    # canny filter anwenden
    cannybild_array = cv2.Canny(medianbild_array,threshold1=15, threshold2=20)
    # plotten
    plt.imshow(cannybild_array,cmap='grey')
    plt.show()
    # return cannybild_array
    return cannybild_array


'''
TEST

from Bildbearbeitung.graustufenumwandlung import graustufenumwandlung
pfad = r''
canny_edge(graustufenumwandlung(pfad))
'''