markalar = ["opel","bmw","togg"]

# index=1
# for marka in markalar:
#     print(f"{index}-{marka}")
#     index+=1  #bu normal yol


# obj1=enumerate(markalar)
# print(type(obj1))#enumarete clası
# print(list(obj1))#liste haline getir

# for marka in enumerate(markalar):
#     print(marka)#liste haline getirir

# for index,marka in enumerate(markalar,1):
#     print(f"{index}-{marka}") #liste haline getirir alt alta   

#-----zip----(liste birleştir)

numara=[100,200,300]
ogrenci=["Ali","Ayşe","Canan"]
print(list(zip(numara,ogrenci)))
#sırasıyla listeyle birleştirir

for no,isim in zip(numara,ogrenci):
    print(no,isim) #alt alta listeler dizidekileri