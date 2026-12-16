# 1-"Toyota,Bmw,Renault,Mercedes" elemanlarına sahip markalar isimli bir liste oluşturunuz

markalar=["Toyota","Bmw","Renault","Mercedes"]
# print(markalar)

# 2-Liste kaç elemanlıdır?
adet=len(markalar)
print(adet)

# 3-Listenin ilk ve son elemanı nedir?

print(markalar[0],markalar[-1])

# 4-"Reanult" markasını "Togg" ile güncelleyiniz.

markalar[2]="Togg"
sonuc=markalar
print(sonuc)

# 5-"Togg" listenin bir elemanı mıdır?

sonuc="Togg" in markalar
print(sonuc)

# 6- Listenin ilk 2 elemanını alınız.

sonuc=markalar[0:2]
print(sonuc)

# 7-Listenin sonuna "Ford" ve "Citroen" markalarını ekleyiniz

sonuc=markalar+["Ford","Citroen"]
print(sonuc)

# 8-Listenin son elemanını siliniz.

del markalar[-1]
sonuc=markalar
print(sonuc)
# 9-Aşağıdaki verileri liste içerisinde saklayınız
#     ogrenci1:Evrim Boyraz 2006[50,60,70]
#     ogrenci2:Berkan Boyraz 2011[30,20,90]
#     ogrenci3:Adil Boyraz 2004[80,70,50]

ogrenci1=["Evrim","Boyraz",2006,[50,60,70]]
ogrenci2=["Berkan","Boyraz",2011,[30,20,90]]
ogrenci3=["Adil","Boyraz",2004,[60,60,90]]

ogrenciler=[["Evrim"],["Boyraz"],[2006],[50,60,70]],[["Berkan"],["Boyraz"],[2011],[30,20,90]],[["Adil"],["Boyraz"],[2004],[60,60,90]]

ogrenciler=[ogrenci1,ogrenci2,ogrenci3]
print(ogrenciler)


# 10-Öğrencilerin yaşlarını hesaplayınız.

ogrenci1Yas=(2026-ogrenci1[2])
ogrenci2Yas=(2026-ogrenci2[2])
ogrenci3Yas=(2026-ogrenci3[2])
print("ogrenci1 yaşı: ",ogrenci1Yas)
print("ogrenci2 yaşı: ",ogrenci2Yas)
print("ogrenci3 yaşı: ",ogrenci3Yas)

# 11-Öğrencilerin not ortalamasını hesaplayınız

notEvrim=((ogrenciler[0][3][0]+ogrenciler[0][3][1]+ogrenciler[0][3][2])/3)
notBerkan=((ogrenciler[1][3][0]+ogrenciler[1][3][1]+ogrenciler[1][3][2])/3)
notAdil=((ogrenciler[2][3][0]+ogrenciler[2][3][1]+ogrenciler[2][3][2])/3)

print("Evrimin Notu:",notEvrim)
print("Berkanın Notu:",notBerkan)
print("Adilin Notu:",notAdil)

