title="Python ile Programlama Dersleri"

#1- 'title' değişkeni içerisindeki karakter sayısı nedir?

#2-'title' içerisindeki 'pyhton' kelimesini alın.

#3-'title' değişkeninin ilk 5 ve son 5 karakterini alın.

#4-'title' değişkenini tersten yazdırınız.

#5-Klavyeden girilen öğrenci bilgisine göre örnek verilen cümleyi yazdırınız.

#Örnek:Çınar Turan isimli öğrencinin 1.notu 60, 2. notu 60 ve not ortalaması 60 olarak hesaplanmıştır.

"""
1. Cevap
adet=len(title)
print(adet)
"""

"""
2. Cevap
print(title[0:7])
"""

"""
3. Cevap
print(title[:6])
print(title[-5:])
"""

"""
4. Cevap
print(title[::-1]
"""

"""
5. Cevap
ad=input('ad: ')
soyad=input('soyad: ')
not1=input('1.not: ')
not2=input('2.not: ')
ortalama= (float(not1)+float(not2))/2
sonuc= f"{ad} {soyad} isimli öğrencinin 1.notu {not1}, 2. notu {not2} ve not ortalaması {ortalama} olarak hesaplanmıştır."
print(sonuc)

"""