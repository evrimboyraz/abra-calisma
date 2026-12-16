#yapıcı method
#self sınıftan türetilcek nesnelerden bahseder 
class Product:
    def __init__(self,name,price,isActive):
        self.name=name
        self.price=price
        self.isActive=isActive

        
#Instance,object
p1=Product("Iphone","5000TL",True)
p2=Product("Samsung","4999TL",True) 
p3=Product("Mac","90000",False)   

urunler=[p1,p2,p3]

for urun in urunler:
    if urun.isActive:
        print(f"ürün adı:{urun.name} ürün fiyatı: {urun.price}")

# sonuc=type(p1)
# sonuc=type(p2)
# sonuc=p1.name
# sonuc=p2.name
# sonuc=p3.price

# print(sonuc)
