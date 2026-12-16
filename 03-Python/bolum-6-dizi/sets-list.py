meyveler = {"elma","armut","kiraz"}
meyveler2= {"elma","armut","kiraz","kavun"}
#aynı eleman birden fazla varsa silmeye gerek yok set otomatikmen siliyor aynı değeri

# çıktıda yerleri değişebilir indekslenmiyor

# sonuc=meyveler[0] #indeks böyle bişey olmaz setlerde

# for x in meyveler:
#     print(x)  #elemanları listeleme

# sonuc="elma" in meyveler #herhangi elemanı sorgulama true/false

# meyveler.add("karpuz")#ekleme ama indeksi rastgele koyar 

# meyveler.update(meyveler2)#ekler aynılarını tekrar yazmaz

# meyveler.remove("elma")#eleman siler listede bulunan elemanları ancak siler yoksa eror verir

# meyveler.discard("armut")#eleman siler

# sonuc = meyveler

# meyveler.pop()#hangi elemanları siler değişir

# meyveler.clear()#tüm elemanları siler

sonuc=meyveler

print(sonuc)
