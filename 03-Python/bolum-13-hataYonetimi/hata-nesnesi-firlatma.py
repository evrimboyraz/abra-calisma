# print(10/0)

# x=10

# if x > 5:
#     raise ValueError("x 5 den büyük olamaz.")
#     #raise Exception("x 5 den büyük olamaz.")
    
def renklendir(text,renk):
    renkler=("blue","red","white","black","orange")
    if type(text) is not str:
        raise TypeError("text str tipinde olmalıdır.")
    
    if type(renk) is not str:
            raise TypeError("Renk str tipinde olmalıdır.")


 
     
try:
    renklendir("selam",10)
    renklendir("selam","red")
    renklendir("merhaba","yellow")
except(TypeError,ValueError) as ex:
     print(ex)    
