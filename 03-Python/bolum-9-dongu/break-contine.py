isim ="dEvrimdf"

# for harf in isim:
#     if(harf=="d"):
#         continue#geçici geçer
#         break#döngüyü bitirir
#     print(harf)

# i=0
# while(i<5):
#     i+=1
#     if(i==2):
#         continue #bunu dediğimiz için atlar o değeri ama break deseydik dögüyü bitirir.
#     print(i)

i=0
toplam=0

while(i<=100):
    i+=1
    if(i%2==1):
        continue
    toplam+=i
print(toplam)    