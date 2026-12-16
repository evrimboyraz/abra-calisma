# with open("markalar.txt","a") as file:
#     file.write("6-BMW")
# with open("bolum-11-DosyaYonetim/markalar.txt","r+" encoding="utf-8") as file:
    
#         file.seek(0)
#         file.write("1-Toyota")

# with open("bolum-11-DosyaYonetim/markalar.txt","r" encoding="utf-8") as file:
#     print(file.read())    

# with open("bolum-11-DosyaYonetimi/markalar.txt", "w", encoding="utf-8") as file:
#     file.write("Mercedes\n")
#     file.write("BMW\n")
#     file.write("Audi\n")

# with open("bolum-11-DosyaYonetimi/markalar.txt", "r+", encoding="utf-8") as file:
#     markalar=file.read()
#     markalar="1-Toyota\n"+markalar
#     file.seek(0)
#     file.write(markalar)
#     #hepsinin okumasını istiyoruz

with open("bolum-11-DosyaYonetimi/markalar.txt","r+",encoding="utf-8") as file:
    markalar=file.readlines()
    markalar.insert(2,"3-Renault\n")
    file.seek(0)
    # for marka in markalar:
    #     file.write(marka)
    # print(markalar)
    file.writelines(markalar)#böylede yazabiliriz

with open("bolum-11-DosyaYonetimi/markalar.txt", "r", encoding="utf-8") as file: 
    print(file.read())       