import modul

sonuc = modul.sayi
sonuc=modul.sayilar
sonuc=modul.urun
sonuc=modul.urun["renkler"]
sonuc=modul.toplama(5,9)

import modul as m #module takma isim

sonuc=m.sayi

from modul import sayi,sayilar

sonuc=sayi #böylece modulun m sini yazmaya gerek yoko

from modul import*
sonuc=urun #yıldız koyarak ulaşmak istedigi tüm şeylere erişir

print(sonuc)

