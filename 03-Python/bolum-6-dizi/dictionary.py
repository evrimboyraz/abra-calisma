# ---Sıradan yol---

# sehirler=['kocaeli','istanbul']
# plakalar=[41,34]

# print(plakalar[0],sehirler[0])
# print(plakalar[1],sehirler[1])

# print(plakalar[sehirler.index('istanbul')])
# print(plakalar[sehirler.index('kocaeli')])


# ---dictionary---

plakalar={
    'kocaeli':41,
    'istanbul':34
 } #ilk key sonra value değeri gelir

plakalar['izmir']=36
#eğer plakalar listesinde 36 olarak kayıtlıysa 35 olarak günceller yoksa şimdiki

print(plakalar['kocaeli'])
print(plakalar['istanbul'])
print(plakalar['izmir'])