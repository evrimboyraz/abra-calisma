def toplam():
    return 10+20
sonuc = toplam()

print(sonuc)

def yasHesapla():
    return 2024-1983

print(yasHesapla())

def yil():
    import datetime
    return datetime.datetime.now().year

def saat():
    import datetime
    return datetime.datetime.now().hour

def selamlama():
    if(saat()<12):
        return "Günaydın"
    else:
        return "Merhaba" \

print(selamlama())
        