import sys
sys.path.append("./")
import numpy as np

# korrigierte version vom 20.12.26
def punkte_mitteln(array):
    arr = np.asarray(array, dtype=float)
    if arr.size == 0:
        return np.zeros((1, 2), dtype=float)
    # mittel von y und x werten nehmen
    mittel = np.mean(arr, axis=0)
    return mittel.reshape(1, 2)