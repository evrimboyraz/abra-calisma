def full_name(firstname:str,lastname:str)->str: #bu daha güvenliymiş
    return f"Your name: {firstname}, last name: {lastname}"

sonuc=full_name("Evrim","Boyraz")
sonuc=full_name(lastname="Boyraz",firstname="Evrim")#hangi parametre oldugunu yazarsak sıralaması önemli olmaz.
sonuc=full_name(lastname="Boyraz",firstname="Evrim")
sonuc=full_name(firstname="Evrim",lastname="Boyraz")
print(sonuc)