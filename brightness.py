# import library
import cv2 as cv

img = cv.imread(r"/home/rafif-arka/Pictures/Camera/Photo-tes.jpeg")

if img is None:
    print("Image not found")
else:
    # membuat gambar lebih cerah
    # tambahkan nilai 50 ke semua channel (B, G, R)
    bright_img = cv.add(img, 50)  # cv.add otomatis clipping 0-255

    # tampilkan gambar
    cv.imshow("Ogambar asli", img)
    cv.imshow("brignest gambar dinaikin", bright_img)

    cv.waitKey(0)
    cv.destroyAllWindows()
