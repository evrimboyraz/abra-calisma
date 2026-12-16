# local scope =>scpoe kapsam demek fonksiyon içindeki değişkeblerin tanımlandıgı alan var 
# global scope

# x="global scope"
# def my_func():
#     x="local scope"
#     print(x)

# my_func()
# print(x)   

# #farklı alanlarda tanımlanan x değişkenleri

# name="Çınar"
# def change_name(new_name):
#     global name #globaldeki yani çınarı temsil etsin
#     name=new_name
#     print(name)

# change_name("Ada")#local
# print(name)#global    

# ---iç içe fonksiyonlarda ise--- içtekini alır
# name="global string"
# def greeting():
#     # name="Çınar"

#     def hello():
#         # name="Ada"
#         print("hello",name)
#     hello()    
# greeting()    


x=50
def test(x):
    #(global x) dersek dışardakiyle aynı olucak 
    print(f"x:{x}")
    x=100
    print(f"changed x to {x}")

test(x)
print(x)    