print(("^")*7,"POWER CALCULATOR",("^")*7,"\n")
b_n = int(input("Please type your base number: "))
exponent = int(input("Please type your exponent: "))
result = 1

for i in range(1,exponent+1):
    result = result * b_n 

print("\nResult =",result)
    
#print("The product of it is",b_n ** exponent)

