def month(n):
    names = ['January', 'February', 'March', 'April', 'May', 'June',
             'July', 'August', 'September', 'October', 'November', 'December']
    if n >= 1 and n <= 12:
        return names[n - 1]
    return 'Incorrect month number'
