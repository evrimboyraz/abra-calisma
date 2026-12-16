# open(dosya_adi,dosya_erisim_modu)
# dosya_erisim_modu => dosyayı hangi amaçla açtığımızı belirtir.

# "r":(Read) okuma Dosya konumda yoksa hata verir.
# "w":(Write) yazma modu.
# **Dosyayı konumda oluşturur.
# **Dosya içeriğini siler ve yeniden ekleme yapar
# "a":(Append) ekleme. Dosya konumda yoksa oluşturur.
# "r+":Hem okuma hem yazma modunda açılır.Dosya konumda yoksa hata verir.

from pathlib import Path

dosya_yolu = Path(__file__).parent / "dosya.txt"

with open(dosya_yolu, "r+", encoding="utf-8") as file:
    file.seek(20)
    print(file.read())
    file.write("ncü satır\n")