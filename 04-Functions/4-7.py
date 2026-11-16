def time_string(hours, minutes, time_format):
    if time_format == '24':
        return f'{hours:02d}:{minutes:02d}'
    if hours < 12:
        suffix = 'am'
    else:
        suffix = 'pm'
    hours12 = hours % 12
    if hours12 == 0:
        hours12 = 12
    return f'{hours12}:{minutes:02d}{suffix}'

print(time_string(15, 38, '24'))
print(time_string(8, 3, '24'))
print(time_string(0, 5, '24'))
print(time_string(11, 15, '12'))
print(time_string(0, 7, '12'))
print(time_string(7, 30, '12'))
print(time_string(12, 46, '12'))
print(time_string(13, 10, '12'))
print(time_string(19, 2, '12'))

