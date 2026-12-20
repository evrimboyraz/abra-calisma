import json
import time

# 1) Verilerin okunması
dosya_adi = input("JSON dosyasının adı (örn. veri.json): ")

with open(dosya_adi, "r", encoding="utf-8") as f:
    veri = json.load(f)

A = set(veri["liste1"])
B = set(veri["liste2"])

print("A kümesi:", A)
print("B kümesi:", B)

# 2) Küme işlemleri + 3) Süre ölçümü
sonuc = {}

def olc(isim, islem):
    baslangic = time.perf_counter()
    kume = islem()
    sure = time.perf_counter() - baslangic
    sonuc[isim] = {
        "sonuc": sorted(kume),
        "sure_saniye": sure
    }
    print(f"{isim}: {sorted(kume)}  (süre: {sure:.9f} sn)")

olc("birlesim", lambda: A | B)
olc("kesisim", lambda: A & B)
olc("fark_A_eksi_B", lambda: A - B)
olc("fark_B_eksi_A", lambda: B - A)

# 4) Sonuçların kaydedilmesi
with open("sonuc.json", "w", encoding="utf-8") as f:
    json.dump(sonuc, f, ensure_ascii=False, indent=2)

print("\nSonuçlar sonuc.json dosyasına kaydedildi.")