def f(number):
    digits = str(abs(number))
    total = 0
    for char in digits:
        if digits.count(char) > 1:
            total += int(char)
    return total

if __name__ == "__main__":
    print(f(1027))
    print(f(230335))
    print(f(513553007))
