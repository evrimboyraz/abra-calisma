import re
import time
from collections import Counter

# 1) Metnin alınması
dosya_adi = input("Metin dosyasının adı (örn. metin.txt): ")

with open(dosya_adi, "r", encoding="utf-8") as f:
    metin = f.read()

# 2) Metin analizi
t0 = time.perf_counter()

kelimeler = re.findall(r"\w+", metin.lower())
toplam_kelime = len(kelimeler)

sayac = Counter(kelimeler)
en_sik_kelime, en_sik_adet = sayac.most_common(1)[0]

cumleler = [c for c in re.split(r"[.!?]+", metin) if c.strip()]
cumle_sayisi = len(cumleler)

ort_uzunluk = sum(len(k) for k in kelimeler) / toplam_kelime

analiz_suresi = time.perf_counter() - t0

print("\n--- ANALİZ ---")
print("Toplam kelime sayısı:", toplam_kelime)
print(f"En sık kelime: {en_sik_kelime} ({en_sik_adet} kez)")
print("Cümle sayısı:", cumle_sayisi)
print(f"Ortalama kelime uzunluğu: {ort_uzunluk:.2f}")

# 3) Kelime arama
aranan = input("\nAranacak kelime: ").strip()

t0 = time.perf_counter()
eslesme = len(re.findall(r"\b" + re.escape(aranan) + r"\b", metin, flags=re.IGNORECASE))
arama_suresi = time.perf_counter() - t0

print(f"'{aranan}' kelimesi {eslesme} kez geçiyor.")

# 4) Kelime değiştirme
degisen = 0
degistirme_suresi = 0.0
yeni_kelime = ""

if eslesme > 0:
    onay = input("Değiştirilsin mi? (e/h): ").strip().lower()
    if onay == "e":
        yeni_kelime = input("Yeni kelime: ").strip()
        t0 = time.perf_counter()
        yeni_metin, degisen = re.subn(
            r"\b" + re.escape(aranan) + r"\b",
            yeni_kelime,
            metin,
            flags=re.IGNORECASE,
        )
        degistirme_suresi = time.perf_counter() - t0

        with open(dosya_adi, "w", encoding="utf-8") as f:
            f.write(yeni_metin)
        print(f"{degisen} kelime değiştirildi ve dosya kaydedildi.")

# 5-6) Rapor
with open("operation_report.txt", "w", encoding="utf-8") as f:
    f.write("METİN ANALİZ RAPORU\n")
    f.write("===================\n")
    f.write(f"Dosya: {dosya_adi}\n")
    f.write(f"Toplam kelime sayısı: {toplam_kelime}\n")
    f.write(f"En sık kelime: {en_sik_kelime} ({en_sik_adet} kez)\n")
    f.write(f"Cümle sayısı: {cumle_sayisi}\n")
    f.write(f"Ortalama kelime uzunluğu: {ort_uzunluk:.2f}\n\n")
    f.write(f"Aranan kelime: {aranan}\n")
    f.write(f"Eşleşme sayısı: {eslesme}\n")
    f.write(f"Yeni kelime: {yeni_kelime if yeni_kelime else '-'}\n")
    f.write(f"Değiştirilen kelime sayısı: {degisen}\n\n")
    f.write(f"Analiz süresi: {analiz_suresi:.9f} sn\n")
    f.write(f"Arama süresi: {arama_suresi:.9f} sn\n")
    f.write(f"Değiştirme süresi: {degistirme_suresi:.9f} sn\n")

print("\nRapor operation_report.txt dosyasına kaydedildi.")