# liste = [1,2,3,4]

# for i in range(1,100,2):#1 den başla 100 e kadar ikişer artttır
#     print(i)


rng = range(10)#baslangıc belirtmediginzde 0 dan başlar bitiş dahil olmaz
rng=range(0,-20,-1)
rng= range(10,20)
rng=range(100,200,20)
sonuc=list(rng)
print(sonuc)

for i in range(50,200):
    if(i%2==0):
     print(i)