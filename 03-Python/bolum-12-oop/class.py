# Class
class Product:
    pass
#method
#attribute,property (ögeleri)

# Instance,Nesne
p1=Product()
p2=Product()

sonuc=type(p1)#p1 nesnesi clastan türetilmiş nesne
sonuc=p1#obje çıktısı verir 0x00... hangi adreste oluştugunu gösterir
print(sonuc)