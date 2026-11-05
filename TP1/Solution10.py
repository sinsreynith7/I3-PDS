#Problem 10 : Prime Numbers and Goldbach's Conjecture
def is_prime(n):
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True

print("Prime numbers below 50: ", end=" ")
for num in range(2, 50):
    if is_prime(num):
        print(num, end=" ")

print()
prime_count = 0
for num in range(2, 100):
    if is_prime(num):
        prime_count += 1
print(f"Total prime numbers below 100: {prime_count}")

def goldbach(n):
    for p in range(2, n):
        if is_prime(p):
            q = n - p
            if is_prime(q):
                return (p, q)
    return None

for even_num in range(4, 31, 2):
    pair = goldbach(even_num)
    if pair is not None:
        p, q = pair
        print(f"{even_num:3} = {p} + {q}")

conjecture_hold = True
for even_num in range(4, 10001, 2):
    if goldbach(even_num) is None:
        conjecture_hold = False
        break
print(f"Goldbach holds for every even number from 4 to 10000: {conjecture_hold}")