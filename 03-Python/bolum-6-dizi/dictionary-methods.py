# Dictionary metotları

yemekTarifi = {
    "yemekAdi":"Musakka",
    "yemekTarifi":"tarif açıklaması",
    "resim":"1.jpg"
}

#--ELEMANLARA ERİŞİM YÖNTEMLERİ-(access items)
sonuc=yemekTarifi["yemekAdi"]
sonuc =yemekTarifi.get("yemekAdi")
sonuc=yemekTarifi.keys()#key kısmını liste şeklinde getirir.
sonuc=yemekTarifi.values()#value bilgilerini liste getirir
sonuc=yemekTarifi.items()#keyvalue şeklinde listeler olarak getirir

#--ELEMANLARI GÜNCELLEME-(update items)

yemekTarifi["yemekAdi"]="Mantı"
yemekTarifi.update({"yemekAdi":"Mantı"})
sonuc=yemekTarifi

#--Delete items--

yemekTarifi.pop("yemekAdi")
yemekTarifi.popitem()#listeye son eklenen elemanı siler
yemekTarifi.clear()#listedeki tüm elemanları siler



#--copy=> referans

sonuc=yemekTarifi
print(sonuc)