# Bankamatik Uygulaması

# Hesap bilgileri tutulacak.(dict)
# menu,paraCekme,bakiyeSorgula,paraYatirma fonksiyonları tanımlanıcak.

# çekilmek istenen tutar hesapta yoksa ek hesabın kullanılmak istendiği sorulucak

hesaplar = [
    {
        "ad": "Evrim Boyraz",
        "hesapNo": "12345",
        "bakiye": 75000,
        "ekHesap": 20000,
        "username": "evrimbyrz",
        "password": "1234"
    },
    {
        "ad": "Hiranaz Alıcıkuş",
        "hesapNo": "7245",
        "bakiye": 50000,
        "ekHesap": 10000,
        "username": "alicikus.0",
        "password": "1289"
    }
]


def menu(hesap):
    print("\n")
    print(f"Merhaba, {hesap['ad']}")
    print("1- Bakiye Sorgulama")
    print("2- Para Çekme")
    print("3- Para Yatırma")
    print("4- Çıkış")

    islem = input("Yapmak istediğiniz işlem: ")

    if islem == "1":
        bakiyeSorgula(hesap)

    elif islem == "2":
        paraCekme(hesap)

    elif islem == "3":
        paraYatirma(hesap)

    elif islem == "4":
        print("Çıkış yapılıyor...")
        return

    else:
        print("Yanlış seçim yaptınız.")

    menu(hesap)


def bakiyeSorgula(hesap):
    print(f"Mevcut bakiye: {hesap['bakiye']} TL")
    print(f"Ek hesap limiti: {hesap['ekHesap']} TL")


def paraCekme(hesap):
    miktar = float(input("Çekmek istediğiniz miktar: "))

    if miktar <= 0:
        print("Geçerli bir miktar giriniz.")
        return

    if hesap["bakiye"] >= miktar:
        hesap["bakiye"] -= miktar
        print("Paranızı alabilirsiniz.")

    else:
        toplam = hesap["bakiye"] + hesap["ekHesap"]

        if toplam >= miktar:
            ekHesapKullanimIzni = input(
                "Bakiyeniz yetersiz. Ek hesap kullanılsın mı? (e/h): "
            )

            if ekHesapKullanimIzni == "e":
                kullanilacakMiktar = miktar - hesap["bakiye"]

                hesap["bakiye"] = 0
                hesap["ekHesap"] -= kullanilacakMiktar

                print("Paranızı alabilirsiniz.")

            else:
                print("İşlem iptal edildi.")

        else:
            print("Üzgünüz, toplam bakiyeniz yetersiz.")


def paraYatirma(hesap):
    miktar = float(input("Yatırmak istediğiniz miktar: "))

    if miktar <= 0:
        print("Geçerli bir miktar giriniz.")

    else:
        hesap["bakiye"] += miktar
        print(f"{miktar} TL hesabınıza yatırıldı.")
        print(f"Güncel bakiyeniz: {hesap['bakiye']} TL")


def login():
    username = input("Username: ")
    password = input("Parola: ")

    isLoggedIn = False

    for hesap in hesaplar:
        if hesap["username"] == username and hesap["password"] == password:
            isLoggedIn = True
            menu(hesap)
            break

    if not isLoggedIn:
        print("Username ya da parola yanlış.")


login()