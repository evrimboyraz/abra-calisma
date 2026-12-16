def selamlama(isim,mesaj="İyi günler"):#iyigünler default olarak otomatikmen yazılır eksik değer olduğunda
    return f"{mesaj} {isim}"
sonuc=selamlama("Evrim","merhaba")
sonuc=selamlama("Evrim")
# sonuc=selamlama()#hata alır

def usAlma(taban,us=2):
    #fonksiyonun ancak son parametresini default yapabiliriz ilkini yaparsak tabana değer verirsek hata alırız.
    return taban**us

sonuc=usAlma(2,3)
sonuc=usAlma(5)#sadece 5 gönderirsek default ordaki 2 değerini döndürür.

def toplam(a,b):
    return a+b

def cikarma(a,b):
    return a-b

def islem(a,b):
    return toplam(a,b)


def islem(a,b):
    return cikarma(a,b)

sonuc=islem(10,20) 

def islem(a,b,fn):
    return fn(a,b)
sonuc=islem(10,20,cikarma)#sonuc kısmına yazarakta fonksiyonu calısır

def islem(a,b,fn=toplam): #böylede defaut şeklinde yapabilirz
    return fn(a,b)
sonuc=islem(10,20)

print(sonuc)