# import library
import cv2 as cv
import numpy as np

# load-image
img = cv.imread(r"/home/rafif-arka/Pictures/Camera/Photo-tes.jpeg")

if img is None:
    print("Image not found")
else:
    # cek dimensi asli
    h, w = img.shape[:2]
    print("dimensi gambar asli:", w, "x", h, "px")

    # --- tentukan ukuran maksimal jendela supaya gambar tidak kepotong ---
    max_width = 800
    max_height = 600

    # hitung skala agar proporsional
    scale_w = max_width / w
    scale_h = max_height / h
    scale = min(scale_w, scale_h)  # ambil skala terkecil

    # ukuran baru
    new_w = int(w * scale)
    new_h = int(h * scale)

    # resize gambar
    img_resized = cv.resize(img, (new_w, new_h), interpolation=cv.INTER_AREA)
    print("Resized dimensi gambar:", new_w, "x", new_h, "px")

    # --- buat gambar negasi (inverse) ---
    img_neg = 255 - img_resized

    # tampilkan gambar
    cv.imshow("gambar resize", img_resized)
    cv.imshow("gambar negasi", img_neg)

    # tunggu input tombol
    cv.waitKey(0)
    cv.destroyAllWindows()
