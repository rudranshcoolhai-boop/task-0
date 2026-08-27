def is_prime(n):
    if n <= 1:
        return False
        
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            break
    else:
        # When does the else block associated with a for loop execute?
        # Answer: It executes ONLY if the loop completes normally without 
        # hitting a 'break' statement. If 'break' is triggered, 'else' is skipped.
        return True
        
    return False

if __name__ == "__main__":
    # Test cases from the PDF
    print(is_prime(7))
    print(is_prime(12))
    
    # Print primes up to N
    try:
        N = int(input())
        primes = []
        for num in range(2, N + 1):
            if is_prime(num):
                primes.append(str(num))
        
        print(" ".join(primes))
    except ValueError:
        pass
