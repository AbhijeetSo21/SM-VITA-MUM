def is_prime(n):
    if n < 2:
        return False
    for i in range (2, n):
        if n % i == 0:
            return False
    return True

for i in range(2, 50):
    if is_prime(i) and is_prime(i+2):
        print((i, i+2))

print(type(is_prime))