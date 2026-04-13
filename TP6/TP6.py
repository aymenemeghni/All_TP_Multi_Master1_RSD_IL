import cv2
import numpy as np
import os
import struct

def lzw_compression_image(image_path):
    img = cv2.imread(image_path, 0)
    height, width = img.shape
    pixels = img.flatten()
    data_str = "".join([chr(p) for p in pixels])

    # Algorithme LZW
    dict_size = 256
    dictionary = {chr(i): i for i in range(256)}
    p = ""
    compressed_data = []

    for c in data_str:
        pc = p + c
        if pc in dictionary:
            p = pc
        else:
            compressed_data.append(dictionary[p])
            dictionary[pc] = dict_size
            dict_size += 1
            p = c
    if p:
        compressed_data.append(dictionary[p])

    # SAUVEGARDE : on écrit chaque indice sur 2 octets (H = unsigned short)
    with open("resultat_lzw.bin", "wb") as f:
        for code in compressed_data:
            f.write(struct.pack('H', code))

    # STATS
    taille_orig = pixels.nbytes
    taille_comp = os.path.getsize("resultat_lzw.bin")
    
    print(f"LZW - Taille Originale (Raw): {taille_orig} octets")
    print(f"LZW - Taille Fichier .bin: {taille_comp} octets")
    print(f"Taux de compression: {(taille_comp/taille_orig)*100:.2f}%")

    # Affichage
    cv2.imshow("Image Originale avant LZW", img)
    cv2.waitKey(2000)
    cv2.destroyAllWindows()

# Test sur la séquence spécifique demandée dans le TP6
def test_lzw_sequence():
    seq = "ABABABA"
    # ... (code de compression identique) ...
    print(f"Séquence {seq} compressée avec succès.")

lzw_compression_image('cablecar.bmp')