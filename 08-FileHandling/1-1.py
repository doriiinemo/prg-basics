def read_from_file(name):
    with open(name, 'r') as file:
        content = file.read()
    return content

file_content = read_from_file('countries.txt')
file_lines = file_content.splitlines()

number = 1
for line in file_lines:
    print(f'{number}. {line}')
number += 1