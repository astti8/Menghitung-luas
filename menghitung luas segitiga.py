def hitung_luas_segitiga_alas_tinggi(alas, tinggi):
    if alas <= 0 or tinggi <= 0:
        return "Alas dan tinggi harus bernilai positif."
    luas = 0.5 * alas * tinggi
    return luas
alas_segitiga = 10
tinggi_segitiga = 5
luas_hasil = hitung_luas_segitiga_alas_tinggi(alas_segitiga, tinggi_segitiga)
print(f"Alas: {alas_segitiga}")
print(f"Tinggi: {tinggi_segitiga}")
print(f"Luas segitiga adalah: {luas_hasil}")