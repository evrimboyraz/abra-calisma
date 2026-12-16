# Dosya açmak ve oluşturmak için open() fonksiyonu kullanılır.

# Kullanımı: open(dosya_adi,dosya_erisime_modu)
# Dosya erisme modu: dosyayı hangi amaçla açtıgımızı belirtir.
# "r" okuma modu: okuma modu belirtilen konumda dosya olmalıdır.
# seek: cursor konumu


# import os

# dosya_yolu = os.path.join(os.path.dirname(__file__), "log.txt")

# f = open(dosya_yolu, "r",encoding='utf-8')#utf8 yazarsak ı harfide okunur


# print(f.read())#cursor mantıgıyla çalışır dosyanın sonuna kadar okur ikinci read print koysak yazıcak bişey bulamaz.

# print(f.read())


# >>> import os
# >>> print(os.getcwd())
# C:\Users\LENOVO\Desktop\BTK_python
# >>> print(os.path.exists("log.txt"))
# False
# >>> f = open("bolum-11-DosyaYonetimi/log.txt", "r", encoding="u\tf-8")
# Traceback (most recent call last):
#   File "<python-input-6>", line 1, in <module>
#     f = open("bolum-11-DosyaYonetimi/log.txt", "r", encoding="utf-8")
# FileNotFoundError: [Errno 2] No such file or directory: 'bolum-11-DosyaYonetimi/log.txt'
# >>> print(os.getcwd())
# C:\Users\LENOVO\Desktop\BTK_python
# >>> print(os.listdir())
# ['.idea', 'bolum-10-fonksiyon', 'bolum-11-DosyaYonetim', 'bolum-5-string', 'bolum-6-dizi', 'bolum-7-operator', 'bolum-8-ifelse', 'bolum-9-dongu', 'degisken-tanimlama-kurallari.py', 'degisken.py', 'degisken.tanimlama.py', 'ilk-python-uygulamasi.py', 'uygulama-degiskenler.py', 'uygulama-veri-tipleri.py', 'veri-tipleri-donusumleri.py', 'veri-tipleri.py']
# >>> f = open("bolum-11-DosyaYonetim/log.txt", "r", encoding="ut\f-8")
# >>> print(f.read())
# 1. Satır
# 2. Satır
# >>> f.seek(0)
# 0
# >>> f.read()
# '1. Satır\n2. Satır'
# >>> f.seek(10)
# 10
# >>> f.read()
# '\n2. Satır'
# >>> f.seek(0)
# 0
# >>> f.readline()
# '1. Satır\n'
# >>> f.readlines()
# ['2. Satır']
# >>> f.seek(0)
# 0
# >>> f.readlines()
# ['1. Satır\n', '2. Satır']
# >>> satirlar=f.readlines()

