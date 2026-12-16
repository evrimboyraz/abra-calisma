# sayilar=[3,5,7,2,12,32,45]

# # 1-"sayilar" listesindeki her bir elemanı yazdırınız.
# for x in sayilar:
#     print(x)

# # 2-"sayilar" listesinde hangi sayılar 3'ün katıdır.

# for sayi in sayilar:
#     if sayi%3==0:
#         print(sayi)

# # 3-"sayilar" listesinde tüm sayıların toplamı nedir?

# toplam=0
# for sayi in sayilar:
#     toplam += sayi
# print(toplam)


# -----------------------
# urunler = ["samsung s24","samsung s22","iphone15","iphone14"]

# # 4-"urunler" listesindeki tüm iphone marka ürünleri listeleyiniz.

# for urun in urunler:
#     index=urun.find('iphone')
#     if index>-1:
#         print(urun)

# # 5-"urunler listesinde kaç adet samsung ürünü vardır"
# adet=0
# for urun in urunler:
#     index=urun.find('samsung')
#     if index>-1:
#         adet+=1
# print(adet)

# urunler = [
#     {"urunAdi":"Hp Victus","fiyat":32999},
#     {"urunAdi":"Lenovo Thinkpad","fiyat":25999},
#     {"urunAdi":"Apple Macbook","fiyat":49999},
#     {"urunAdi":"Huawei Matebook","fiyat":26999},
#     {"urunAdi":"Casper Nirvana","fiyat":20999},
# ]

# # 1- Aşağıdaki örnek cümleyi tüm ürünlere uygulayınız. "Hp victus marka ürünün fiyatı 32999 Türk lirası"

# # for urun in urunler:
# #     print(f"{urun['urunAdi']} marka ürünün fiyatı {urun['fiyat']} Türk lirası." )


# # 2-Ürünlerin fiyatları toplamı nedir?

# # toplam=0
# # for urun in urunler:
# #     toplam+=urun["fiyat"]
# #     print(f"ürün toplamı:{toplam}")

# # 3-25000 ile 40000 arasındaki ürünleri listeleyiniz.

# for urun in urunler:
#     if(urun["fiyat"]>=25000 and urun["fiyat"]<=40000):
#       print(f"{urun["urunAdi"]}")

# # 4-Kullanıcıdan alınan anahtar kelimeye göre ürünleri listeleyiniz.

# kelime = input("aramak istediğiniz ürün: ")

# for urun in urunler:
#    if(urun["urunAdi"].lower().find(kelime.lower())>-1):
#       print(f"{urun['urunAdi']}")
   
   