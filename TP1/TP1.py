import cv2
import numpy as np
import matplotlib.pyplot as plt

# 1. Chargement de l'image
img = cv2.imread('cablecar.bmp')

if img is None:
    print("Erreur : Fichier introuvable.")
else:
    # 2. Informations et Redimensionnement
    height, width, channels = img.shape
    resized_img = cv2.resize(img, (int(width/2), int(height/2)))
    cv2.imwrite('resized_cablecar.jpg', resized_img)

    # 3. Conversion et Canaux (RGB pour Matplotlib)
    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    R, G, B = cv2.split(img_rgb)

    # 4. Padding (Ajout de bordures de 10 pixels)
    padded_image = np.pad(img_rgb, pad_width=((10,10), (10,10), (0,0)), mode='constant', constant_values=0)

    # Affichage
    plt.subplot(1, 2, 1)
    plt.imshow(img_rgb)
    plt.title('Originale')
    plt.subplot(1, 2, 2)
    plt.imshow(padded_image)
    plt.title('Avec Padding')
    plt.show()