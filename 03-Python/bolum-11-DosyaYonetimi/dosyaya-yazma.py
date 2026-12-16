# "w":(Write) yazma modu.
#   **Dosyayı konumda oluşturur.
#   **Eğer konumda aynı dosya varsa dosyayı siler ve yeni oluşturur.

# file = open("bolum-11-DosyaYonetim/dosya.txt", "w", encoding="utf-8")
# file.write("Ayşegül Boyraz\n")#evrimdi ayşegül yaptım evrim kayboldu veri kaybı var ekleme değil yazma işlemi yapar.
#     file.read("Evrim Boyraz\n")
#     # file.close()

with open("bolum-11-DosyaYonetim/dosya.txt", "w", encoding="utf-8") as file:
    file.write("Ayşegül Boyraz\n")
    file.write("Adil Boyraz\n")


with open("bolum-11-DosyaYonetim/dosya.txt", "r", encoding="utf-8") as file:
    for i in file:
        print(i,end="")