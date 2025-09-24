n = int(input("enter the given number: "))

for i in range (2,n):
    if(n%i)==0:
        print("number is not prime")
    else:
        print("number is prime")    
        break