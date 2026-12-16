customers =["sadikturan","ahmetyilmaz","cinarturan","yigitbilgi"]
order_totals = [12000,13000,5000,15000]

# 1-'sadikturan' kullanıcı adıyla yapılan 5000 liralık siparişi listeye ekleyiniz.

customers.append("sadikturan")
order_totals.append(5000)

sonuc=customers
sonuc=order_totals

print(sonuc)

# 2-Son eklenen sipariş siliniz.

customers.pop()
order_totals.pop()
print(order_totals)

# 3-Tüm müşteriler için aşağıdaki özet cümleyi yazdırınız.'<username>' isimli müşterinin sipariş toplamı'<10000>' liradır.

sonuc=f"{customers[0]}  isimli müşterinin sipariş toplamı {order_totals[0]} liradır"
print(sonuc)
sonuc=f"{customers[1]}  isimli müşterinin sipariş toplamı {order_totals[1]} liradır"
print(sonuc)
sonuc=f"{customers[2]}  isimli müşterinin sipariş toplamı {order_totals[2]} liradır"
print(sonuc)
sonuc=f"{customers[3]}  isimli müşterinin sipariş toplamı {order_totals[3]} liradır"
print(sonuc)


# 4-Müşterileri alfabetik olarak sıralayınız.

customers.sort()
print(customers)

# 5-Sipariş toplamlarını azalan şekilde sıralayın
order_totals.sort()
order_totals.reverse()
print(order_totals)

# 6-En düşük sipariş hangisidir
sonuc=min(order_totals)
sonuc=max(order_totals)

# 7-'sadikturan'isimli kullanıcının kaç tane siparişi vardır?
sonuc=customers.count('sadikturan')
print(sonuc)

# 8-Customers listesinden 'ahmetyilmaz' isimli kullanıcıyı siliniz

customers.remove('ahmetyilmaz')
print(customers)

# 9-Listelerdeki tüm içerikleri siliniz
customers.clear()
order_totals.clear()
print(customers)
print(order_totals)

# 10-Kullanıcıdan aldığınız kullanıcı adı ve sipariş toplamlarını listeye ekleyiniz
username=input('müşteri adı: ')
toplam=input('toplam: ')

customers.append(username)
order_totals.append(toplam)

print(customers,order_totals)