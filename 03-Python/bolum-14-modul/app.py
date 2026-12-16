# module1(db): urunler
# module2(methods): urunEkle(),urunGuncelle(),urunlerGetir()
# module3(app):

#yeni ürün ekleme=>urunEkle("iphone15",60000)
#ürün güncelle=>urunGuncelle(1,"iphone15pro",80000)
#ürünleri listele=>urunleriGetir()


from methods import *

sonuc=urunleriGetir()
print(sonuc)

urunEkle("iphone 20",90000)
sonuc=urunleriGetir()

urunGuncelle(1,"iphone15pro",80000)

for i in sonuc:
    print(i["urunAdi"])


