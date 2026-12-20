import time

# Türk alfabesi (29 harf): küçük ve büyük harfler ayrı yazıldı
KUCUK = "abcçdefgğhıijklmnoöprsştuüvyz"
BUYUK = "ABCÇDEFGĞHIİJKLMNOÖPRSŞTUÜVYZ"

# Atbash eşlemesi: ilk harf son harfle, ikinci harf sondan ikinci harfle eşleşir
n = len(KUCUK)
eslesme = {}
for i in range(n):
    eslesme[KUCUK[i]] = KUCUK[n - 1 - i]
    eslesme[BUYUK[i]] = BUYUK[n - 1 - i]

def donustur(metin):
    # Alfabede olan harfi eşleşmesiyle değiştirir; boşluk, noktalama ve diğer karakterler aynen kalır
    return "".join(eslesme.get(harf, harf) for harf in metin)

print("1) Şifrele")
print("2) Şifre çöz")
secim = input("Seçiminiz (1/2): ").strip()

if secim == "1":
    islem = "Şifreleme"
    giris = input("Şifrelenecek metin dosyası (örn. metin.txt): ").strip()
    cikis = "sifreli.txt"
elif secim == "2":
    islem = "Şifre çözme"
    giris = input("Çözülecek şifreli dosya (örn. sifreli.txt): ").strip()
    cikis = "cozulmus.txt"
else:
    print("Geçersiz seçim.")
    raise SystemExit

with open(giris, "r", encoding="utf-8") as f:
    metin = f.read()

t0 = time.perf_counter()
sonuc = donustur(metin)
sure = time.perf_counter() - t0

with open(cikis, "w", encoding="utf-8") as f:
    f.write(sonuc)

# Rapor: "a" modu, önceki kayıtları silmeden sona ekler
with open("rapor.txt", "a", encoding="utf-8") as f:
    f.write(f"İşlem: {islem}\n")
    f.write(f"Giriş dosyası: {giris}\n")
    f.write(f"Çıkış dosyası: {cikis}\n")
    f.write(f"Süre: {sure:.9f} sn\n")
    f.write("-" * 30 + "\n")

print(f"\n{islem} tamamlandı.")
print(f"Sonuç {cikis} dosyasına yazıldı.")
print(f"Süre: {sure:.9f} sn")
print("Rapor rapor.txt dosyasına eklendi.")