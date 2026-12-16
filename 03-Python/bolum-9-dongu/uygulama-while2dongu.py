# Klavyeden girilen n sayıdaki öğrenci bilgisini liste içerisinde saklayınız.
# **dictionary listesi yapısı(ogrenciNo,ogrenciAdiiogrenciSoyad)şeklinde olsun.
# ***ürün ekleme işlemi bittiğinde öğrencileri listeleyiniz.

devammi = 'e'
ogrenciler = []

while (devammi!="h"):
    ogrenciNo = input("Öğrenci no: ")
    ogrenciAdi = input("Öğrenci adı: ")
    ogrenciSoyad = input("Öğrenci soyadı: ")

    ogrenciler.append({
        "ogrenciNo":ogrenciNo,
        "ogrenciAdi":ogrenciAdi,
        "ogrenciSoyad":ogrenciSoyad,
    })

    devammi = input("devam mı? (e/h): ")

for ogrenci in ogrenciler:
    print(f"{ogrenci["ogrenciNo"]} numaralı öğrencinin adı {ogrenci["ogrenciAdi"]} soyadı {ogrenci["ogrenciSoyad"]}")    