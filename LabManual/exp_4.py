a =int(input("Enter the 1st number : "));
b =int(input("Enter the 2nd number : "));
c =int(input("Enter the 3rd number : "));



numbers = [a,b,c];
numbers.sort();
print(f"The sorted values are :",numbers);

print(f"The lowest value is: {numbers[0]}");
print(f"The middlest value is {numbers[1]}");
print(f"The greatest value is {numbers[2]}");