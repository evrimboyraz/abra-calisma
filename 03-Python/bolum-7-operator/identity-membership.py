# --İdentity(benzerlik adres aynımı)--
x=[2,4,6]
y=[2,4,6]
z=y

print(x==y)
print(x is y)#nesneyi kontrol eder aynı adres içindemi misal y z olsaydı true derdi ama false

print(z is y)

# --Membership(varlık içindemi kontrol eder)--

print(20 in x)
