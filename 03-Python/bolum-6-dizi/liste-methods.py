sayilar=[4,6,8,2,65,78,90]
isimler=['ahmet','canan','zeynep','gokhan','ali']

sonuc=min(sayilar)
print(sonuc)
sonuc=min(isimler)
print(sonuc)
sonuc=max(isimler)

#ekleme

sayilar.append(12)
isimler.append('çınar')
sayilar.insert(0, 100)#0. indeksteki veriyi 100 ile değişir
sayilar.insert(-1, 100)
sayilar.insert(-3, 100)
sayilar.insert(len(sayilar), 100)#listenin sonuna 100 ekler

#silme
sayilar.pop()#son elemanı siler
sayilar.pop(0)#ilk elemanı siler
isimler.remove('canan')

#sıralama
sayilar.sort()
isimler.sort()
sayilar.reverse()#tersten sıralama


sonuc=sayilar
sonuc=isimler

sonuc=sayilar.count(4)# saydırır kaç tane 4 olduguna bakar

#arama
sonuc=sayilar.index(2)
print(sonuc)