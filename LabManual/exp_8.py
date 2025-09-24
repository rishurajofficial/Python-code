
def is_prime(n):
  
    if n <= 1:
        return False
    
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True


def find_primes_in_range(start,end):
    prime_numbers = [];
    for number in range(3,100):
        if is_prime(number):
            prime_numbers.append(number);
    return prime_numbers;
primes = find_primes_in_range(3,100);
print(f"The prime numbers between {3} and {100} are:");
print(primes);
