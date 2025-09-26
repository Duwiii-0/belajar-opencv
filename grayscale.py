import cv2 as cv
import numpy as np

img = cv.imread(r"/home/rafif-arka/Pictures/Camera/Photo-tes.jpeg")

# check image
if img is None:
    print("Image not found or type unknown")
else:
    # ambil channel (OpenCV pakai BGR)
    B = img[:, :, 0]
    G = img[:, :, 1]
    R = img[:, :, 2]

    # Grayscale 
    gray = 0.114 * B + 0.587 * G + 0.299 * R
    gray = gray.astype(np.uint8)


    #  hasil
    cv.imshow("Original Image (BGR)", img)
    cv.imshow("Grayscale (Manual Weighted)", gray)

    cv.waitKey(0)
    cv.destroyAllWindows()
