# file = open("log.txt",encoding="utf-8")
# print(file.read())

# file.close()

# with open("bolum-11-DosyaYonetim/log.txt", encoding="utf-8") as file:
#     print(file.read())
#     print(file.read(10))#10 karakter oku
#     print(file.read())
#     print(file.tell())#konumunu gösterir o an
#     #bu sayede birde close diyerek kapatmak zorunda değiliz
try:
    with open("bolum-11-DosyaYonetim/log.txt", encoding="utf-8") as file:
        for i in file:
            print(i,end="")#satır satır okur dosyadaki
except FileNotFoundError as e: #hata gelme durumunda kayıt altına alırız hangi hatalarla karşışaltıgını görürüz           
    print("dosya okuma hatası ")