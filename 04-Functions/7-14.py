def f(detector):
    people = 0
    for char in detector:
        if char == '+':
            people += 1
        elif char == '-':
            people -= 1
        if people >= 3:
            return True
    return False

if __name__ == "__main__":
    print(f("+-+++-+---"))
    print(f("+-+-+-+-"))
    print(f("+-++-+--"))
    print(f("+-++-++-+---"))
