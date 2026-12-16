# 1-Kendisine gönderilen bir kelimeyi belirtilen kez ekranda gösteren fonksiyon yazınız

def yazdir(text,adet):
    return text*adet

print(yazdir("Evrim",6))

# 2-Dikdörtgen alan ve çevresini hesaplayan fonksiyonu yazın.

def dikdortgen(en,boy):
    alan=en*boy
    cevre=(2*en)+(2*boy)
    return f"Alan: {alan}, Çevre: {cevre}"     

print(dikdortgen(20,30))

# 3-Yazı tura uygulamasını fonksiyon kullanarak yapınız.(Random modülü)

def yaziTura():
    import random
    sayi=random.random()
    if sayi > 0.5:
        return "tura"
    else:
        return "yazı"

sonuc=yaziTura()   
print(sonuc)

# 4-Kendisine gönderilen 2 sayı arasındaki tüm asal sayıları bulan fonksiyonu yazınız

def asal (sayi1,sayi2):
    for sayi in range(sayi1,sayi2+1):
        if(sayi>1):
            for i in range(2,sayi):
                if (sayi % i ==0):
                    break
            else:
                print(sayi)
asal(10,30)                    


# 5-Kendisine gönderilen bir sayının tam bölenlerini bir liste şeklinde döndüren fonksiyonu yazınız.

def tamBolenleriBul(sayi):
    tamBolenler=[]

    for i in range (2,sayi):
        if(sayi%i==0):
            tamBolenler.append(i)
    return tamBolenler    
print(tamBolenleriBul(20))
    
