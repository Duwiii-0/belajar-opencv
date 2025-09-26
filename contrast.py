import cv2 as cv

img = cv.imread(r"/home/rafif-arka/Pictures/Camera/Photo-tes.jpeg")

if img is None:
    print("Image not found")
else:
    # ningkatin kontras
    alpha = 1.5  # faktor kontras (>1 = lebih kontras)
    beta = 0     # faktor brightness
    contrast_img = cv.convertScaleAbs(img, alpha=alpha, beta=beta)

    # tampilkan
    cv.imshow("gambar asli", img)
    cv.imshow("contrast", contrast_img)

    cv.waitKey(0)
    cv.destroyAllWindows()
