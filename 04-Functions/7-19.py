def is_prime(number):
    if number < 2:
        return False
    for d in range(2, number):
        if number % d == 0:
            return False
    return True

def f(n):
    count = 0
    number = 1
    while count < n:
        number += 1
        if is_prime(number):
            count += 1
    return number

if __name__ == "__main__":
    print(f(1))
    print(f(5))

