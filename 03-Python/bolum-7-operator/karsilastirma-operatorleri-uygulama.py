# 1-Girilen 2 sayıdan hangisi büyüktür?

# sayi1=int(input("1.Sayıyı giriniz: "))
# sayi2=int(input("2.Sayıyı giriniz: "))

# sonuc=(sayi1>sayi2)
# print(f"{sayi1}{sayi2} den büyük {sonuc}")


# 2-Girilen bir sayının tek çift kontrolünü yapınız.

# sayi1=int(input("1.Sayıyı giriniz: "))
# sonuc=(sayi1%2 == 0)
# print(sonuc)

# 3-Bir öğrencinin girilen 3 notuna göre başarı durumunu kontrol ediniz. 50 ve üstünde başarılı.

sayi1=int(input("1.Notu giriniz: "))
sayi2=int(input("2.Notu giriniz: "))
sayi3=int(input("3.Notu giriniz: "))

ortalama=((sayi1+sayi2+sayi3)/3)
print(f"öğrencinin not ortalaması: {round(ortalama,2)},başarı durumu {ortalama>=50}")
#round()sayıyı yuvarlar virgülden sonraki sayı kaç basamak gösterceğidir