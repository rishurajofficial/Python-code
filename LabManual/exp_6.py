def is_prime(number):
      """
      Checks if a given number is a prime number.

      Args:
          number: An integer to be checked for primality.
 
      Returns:
          True if the number is prime, False otherwise.
     """
      if number <= 1:
          return False 
      for i in range(2, int(number**0.5) + 1):
          if number % i == 0:
              return False  # If divisible by any number in this range, it's not prime
      return True 

try:
    num = int(input("Enter a number: "))
    if is_prime(num):
        print(f"{num} is a prime number.")
    else:
        print(f"{num} is not a prime number.")
except ValueError:
    print("Invalid input. Please enter an integer.")