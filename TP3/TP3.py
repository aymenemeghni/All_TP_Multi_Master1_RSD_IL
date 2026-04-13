import cv2
import numpy as np

def convolution(img, kernel):
    h_img, w_img = img.shape
    h_k, w_k = kernel.shape
    p = h_k // 2
    
    # Padding manuel
    padded = np.pad(img, p, mode='constant', constant_values=0)
    img_conv = np.zeros_like(img, dtype=float)

    for i in range(h_img):
        for j in range(w_img):
            # Zone d'intérêt (ROI)
            roi = padded[i:i+h_k, j:j+w_k]
            img_conv[i, j] = np.sum(roi * kernel)
            
    return np.clip(img_conv, 0, 255).astype(np.uint8)

# Test avec un noyau de détection de contours (Laplacien)
kernel_contour = np.array([[-1, -1, -1],
                           [-1,  8, -1],
                           [-1, -1, -1]])

img = cv2.imread('cablecar.bmp', 0) # Lecture en gris
resultat = convolution(img, kernel_contour)

cv2.imshow("Contours", resultat)
cv2.waitKey(0)