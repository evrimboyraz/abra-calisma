
# ---value types---
# x = 10
# y = 20

# x = y

# y=30

# print(x,y)

# ---Reference(adres eşitlenmesi)---
a=["elma","armut"]
b=["elma","armut"]

a = b #adresleri eşitlenir(kopyalanır)

a[0]="üzüm"
print(a,b)

#liste kopyalama
listeA =[10,20]
listeB = listeA.copy()#farklı bir adreste aynısını kopyalar      #1.yöntem
listeB=list(listeA)    #2. yöntem
listeB[0]= 30
print(listeA,listeB)