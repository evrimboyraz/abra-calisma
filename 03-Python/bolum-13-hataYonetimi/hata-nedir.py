#error 


#error handling
try:
    x = int(input("x: "))
    y = int(input("y: "))
    print(x+y)
except: 
    #try bloğu içinde hata olursa bunu gösterir
    print("Hata oluştu")    
