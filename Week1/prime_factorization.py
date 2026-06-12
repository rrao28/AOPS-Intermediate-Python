def compute_prime_factorization (num):
    output = ""
    primes = {}
    divisor = 2
    while num > 1:
        divisorCount =0
        while num % divisor == 0:
            num = num // divisor
            divisorCount = divisorCount + 1
        if divisorCount > 0:
            primes[divisor] = divisorCount
        divisor = divisor + 1
    return primes

def output_prime_factorization (num):
    primes = compute_prime_factorization(num)
    primeList = list(primes.keys())
    primeList.sort()
    
    for prime in primeList :
        output += str(prime) 
        if primes[prime] > 1:
            output +=  "^" + str(primes[prime])
        output += "*"
    final = output[:-3]
    return final
print(output_prime_factorization(600))
        

        
