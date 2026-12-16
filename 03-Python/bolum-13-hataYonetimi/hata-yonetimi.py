while True:
    try:
        x = int(input("x: "))
        y = int(input("y: "))
        print(x / y)
    except ZeroDivisionError as e:
        print(e)
        print("y sıfır olamaz")
    except ValueError:
        print("x ve y sayısal değer olmalıdır.")
    except (TypeError, KeyError):  # iki hatayı tek blokta da yazabiliriz.
        print("İkisi bi arada")
    except Exception as e:  # genel hata, hiçbirini yazmasak bununla yakalayabiliriz
        print("Bilinmeyen bir hata oluştu")
        print(e)
    else:
        print("Herşey yolunda")
        break
    finally:#ne olursa olsun bunu yap
        print("finally bloğu çalıştı")