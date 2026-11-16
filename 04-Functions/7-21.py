def f(name):
    result = ''
    for word in name.split():
        result += word[0]
    return result

if __name__ == "__main__":
    print(f("Internet of Things"))
    print(f("For Your Information"))
    print(f("Python"))
