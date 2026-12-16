# 1- Yaşı 18' den büyük ya da veli izni varsa bir işte çalışabilir durumunu kontrol ediniz.

veli_izni = False
yas=18
sonuc=(veli_izni)or(yas>=18)

# 2-Ders notu 50-100 arasındaysa geçti değilse kalsın bilgisini yazdırınız.

dersNotu=80
sonuc=(dersNotu<=100 and dersNotu>=50)
print(f"ders geçme durumu: {sonuc}")


# 3-Not ortalaması en az 70 puan ve zayıfı yoksa teşekkür belgesi alabilme durumunu kontrol ediniz.

ortalama=80
zayifSayisi=0

sonuc=(ortalama>=70) and (zayifSayisi==0)
print(f"Teşekkür belgesi alabilme durumu: {sonuc}")

# 4-İşe girmek için en az önlisans ya da lisans mezun olma durumunu kontrol ediniz. Sigara kullanma koşulu.

egitim = 'lise'
sigara_icme = False

sonuc=(egitim=='önlisans')or(sigara_icme==False)

print(f"İşe girebilme durumu: {sonuc}")

# 5- Uygulamaya giriş kontrolünü "username ya da email" ve "parola" için yapınız.

email="eaysegul.com"
username='evrimboyraz'
password="12345"

girilenBilgi=input("email ya da username: ")
girilenParola=input("parola giriniz: ")

sonuc=((email==girilenBilgi)or(username==girilenBilgi))and password==girilenParola

print(sonuc)
