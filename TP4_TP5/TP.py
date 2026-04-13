import cv2
import numpy as np
import os
import matplotlib.pyplot as plt

def rle_codec(image_path):
    # --- ENCODAGE (TP4) ---
    img = cv2.imread(image_path, 0)
    _, thresh = cv2.threshold(img, 127, 255, cv2.THRESH_BINARY)
    height, width = thresh.shape
    pixels = (thresh.flatten() // 255).astype(np.uint8)

    encoded = []
    if len(pixels) > 0:
        curr = pixels[0]
        count = 0
        for p in pixels:
            if p == curr and count < 255:
                count += 1
            else:
                encoded.append((count, curr))
                curr = p
                count = 1
        encoded.append((count, curr))

    # Sauvegarde dans un fichier texte
    with open("resultat_rle.txt", "w") as f:
        for count, val in encoded:
            f.write(f"{count},{val} ")

    # --- DÉCODAGE (TP5) ---
    decoded_pixels = []
    with open("resultat_rle.txt", "r") as f:
        data = f.read().split()
        for item in data:
            c, v = map(int, item.split(','))
            decoded_pixels.extend([v * 255] * c)
    
    img_decoded = np.array(decoded_pixels).reshape((height, width)).astype(np.uint8)

    # --- AFFICHAGE & STATS ---
    taille_orig = os.path.getsize(image_path)
    taille_comp = os.path.getsize("resultat_rle.txt")
    
    print(f"RLE - Taille Originale: {taille_orig} octets")
    print(f"RLE - Taille Compressée: {taille_comp} octets")
    print(f"Taux de compression: {(taille_comp/taille_orig)*100:.2f}%")

    plt.figure(figsize=(10, 5))
    plt.subplot(1, 2, 1); plt.imshow(thresh, cmap='gray'); plt.title("Originale (Binaire)")
    plt.subplot(1, 2, 2); plt.imshow(img_decoded, cmap='gray'); plt.title("Décompressée RLE")
    plt.show()

# Test
rle_codec('cablecar.bmp')