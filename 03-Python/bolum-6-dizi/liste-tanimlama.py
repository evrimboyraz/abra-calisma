programlama_diller=["Python","C#","Java","JavaScript"]

sonuc = programlama_diller
sonuc = type(programlama_diller)
sonuc = programlama_diller[0:2]
sonuc = programlama_diller[:]
sonuc = programlama_diller[-3:-1]
sonuc = programlama_diller[-3:]

#güncelleme
programlama_diller[-1]="Php"
sonuc=programlama_diller
sonuc=len(programlama_diller)#eleman sayısı
sonuc=programlama_diller+["Go","Delph"]#ekleme

sonuc="Python" in programlama_diller #python varmı dizide?

del programlama_diller[0] #eleman silme

for i in programlama_diller:
    print(i) #kısayoldan dizi elemanlarını sıralar

print(sonuc)