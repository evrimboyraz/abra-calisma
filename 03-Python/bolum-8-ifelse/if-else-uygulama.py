# Bir aracın yakıt tipine göre (benzin,dizel,lpg) belirtilen bir mesafede ne kadar yakıt masrafı olduğunu hesaplayan uygulamaayı yapınız

# benzin :39.35
# dizel  :41.71
# lpg    :20.28

# benzin=39.35
# dizel=41.71
# lpg=20.28

# mesafe=float(input("Mesafe: "))
# yakitTipi=(input("Yakıt tipiniz: "))

# if(yakitTipi=='benzin'):
#     print(benzin*mesafe)
# elif(yakitTipi=='dizel'):
#     print(dizel*mesafe)
# elif(yakitTipi=='lpg'):
#     print(mesafe*lpg)
# else:
#     print("Yanlış değer girdiniz.")   
    
    
# Bir öğrencinin 2 yazılı bir sözlü notunu alarak ortalama hesaplayınız ve hesaplanan uygulamaya göre not aralığını karşılık gelen değerlendirmeyi yazdırınız.
# 0-24   => 0
# 25-44  => 1
# 44-54  => 2
# 55-69  => 3
# 70-84  => 4
# 85-100 => 5

yazili1=int(input("1. yazılıyı giriniz: "))
yazili2=int(input("2. yazılıyı giriniz: "))
ortalama=(yazili1+yazili2)/2

if(ortalama<25):
    print("0")
elif(ortalama<44):
    print("1")
elif(ortalama<55):
    print("2")   
elif(ortalama<70):
    print("3")
elif(ortalama<85):
    print("4")    
elif(ortalama<100):
    print("5") 
else:
    print("Tanımsız değer")

