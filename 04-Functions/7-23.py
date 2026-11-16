def f(expression):
    result = int(expression[0])
    i = 1
    while i < len(expression):
        operator = expression[i]
        digit = int(expression[i + 1])
        if operator == '+':
            result += digit
        else:
            result -= digit
        i += 2
    return result

if __name__ == "__main__":
    print(f("2+3"))
    print(f("3+8+1"))
    print(f("2+3-4+5-0"))

