import cv2 as cv

# load-image (gunakan raw string agar path tidak error)
img = cv.imread(r"/home/rafif-arka/Pictures/Camera/Photo-tes.jpeg")

# cek apakah gambar berhasil dibaca
if img is None:
    print("Error: Gambar tidak ditemukan atau path salah!")
else:
    # rotate 180 derajat
    rotated_img = cv.rotate(img, cv.ROTATE_180)

    # tampilkan gambar yang sudah diperkecil
    cv.imshow("gambar asli", img)
    cv.imshow("gambar rotate 180 derajat", rotated_img)
    cv.waitKey(0)
    cv.destroyAllWindows()
