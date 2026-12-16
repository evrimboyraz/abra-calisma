class Product:
    def __init__(self, name, price, isActive):
        self.name = name
        self.price = price
        self.isActive = isActive
        #self bu ürünün kendisi demektir self.name=name demek bu ürünün adı bana verilen isim olsun demektir

    def intro(self):
        return f"ürün adı: {self.name} ürün fiyatı: {self.price} TL"

    def kdv_price(self):
        return self.price * (12/10)


# Instance, object
p1 = Product("Iphone", 5000, True)
p2 = Product("Samsung", 4999, True)
p3 = Product("Mac", 90000, False)

urunler = [p1, p2, p3]

for urun in urunler:
    if urun.isActive:
        print(urun.intro())
        print(urun.kdv_price())