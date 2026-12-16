#Not Uygulaması

#1-Menu
#   1-Not Gir
#   2-Ortalamaları göster   (90-100 ->AA, 85-89 ->BA)
#   3-Notları Kayıt Et 
#   4-Çıkış

# 90-100  AA 
# 80-89   BA 
# 70-74   BB 
# 65-69   CC  
# 50-59   DD  
# 40-49   FD  
# 0-39    FF

def not_hesapla(satir):
    satir = satir.strip()
    liste = satir.split(":")

    ogrenciAdi = liste[0]
    notlar = liste[1].split(",")

    not1 = int(notlar[0])
    not2 = int(notlar[1])
    not3 = int(notlar[2])

    ortalama = (not1 + not2 + not3) / 3

    if ortalama >= 90:
        harf = "AA"
    elif ortalama >= 80:
        harf = "BA"
    elif ortalama >= 70:
        harf = "BB"
    elif ortalama >= 65:
        harf = "CC"
    elif ortalama >= 50:
        harf = "DD"
    elif ortalama >= 40:
        harf = "FD"
    else:
        harf = "FF"

    return f"{ogrenciAdi}:{harf} ({ortalama:.2f})"


def not_gir():
    ad = input("öğrenci adı: ")
    soyad = input("öğrenci soyad: ")
    try:
        not1 = int(input("not 1: "))
        not2 = int(input("not 2: "))
        not3 = int(input("not 3: "))
    except ValueError:
        print("Notlar sayı olmalı, kayıt yapılmadı.")
        return

    with open("bolum-11-DosyaYonetimi/sinav_notlari.txt", "a", encoding="utf-8") as file:
        file.write(f"{ad} {soyad}:{not1},{not2},{not3}\n")


def notlari_oku():
    with open("bolum-11-DosyaYonetimi/sinav_notlari.txt", "r", encoding="utf-8") as file:
        for satir in file:
            if satir.strip() == "":
                continue
            try:
                print(not_hesapla(satir))
            except (IndexError, ValueError):
                print(f"Hatalı satır atlandı: {satir.strip()}")


def notlari_kaydet():
    liste = []
    with open("bolum-11-DosyaYonetimi/sinav_notlari.txt", "r", encoding="utf-8") as file:
        for satir in file:
            if satir.strip() == "":
                continue
            try:
                liste.append(not_hesapla(satir) + "\n")
            except (IndexError, ValueError):
                print(f"Hatalı satır atlandı: {satir.strip()}")

    with open("bolum-11-DosyaYonetimi/sonuclar.txt", "w", encoding="utf-8") as file2:
        file2.writelines(liste)


while True:
    islem = input("1-Not gir\n2-Notları oku\n3-Notları Kayıt et\n4-Çıkış\nSeçiniz: ")

    if islem == "1":
        not_gir()
    elif islem == "2":
        notlari_oku()
    elif islem == "3":
        notlari_kaydet()
    else:
        break