try:
    a = int(input("hey ,Please enter your number :"))
    print(a)

except Exception as e:
    print(e)
#if the try block information is correct then else would be automatically executed...
else:
    print("I am inside else.......")    