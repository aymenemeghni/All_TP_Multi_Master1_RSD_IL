import cv2
import matplotlib.pyplot as plt

img = cv2.imread('cablecar.bmp')
gray_img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
height, width = gray_img.shape

# 1. Parcours par blocs (exemple blocs de 64x64)
block_size = 64
for y in range(0, height, block_size):
    for x in range(0, width, block_size):
        y_end = min(y + block_size, height)
        x_end = min(x + block_size, width)
        block = gray_img[y:y_end, x:x_end]
        # On peut traiter le bloc ici

# 2. Binarisation d'Otsu (Seuillage automatique)
threshold_val, img_otsu = cv2.threshold(gray_img, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
print(f"Le seuil optimal calculé par Otsu est : {threshold_val}")

plt.imshow(img_otsu, cmap='gray')
plt.title('Image Binarisée (Otsu)')
plt.show()