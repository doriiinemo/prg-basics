file_name = 'it_company.csv'
job_title = 'Software Engineer'

number = 1
with open(file_name) as file:
    for line in file:
        if job_title in line:
            print(f'{number}. {line}', end='')
number += 1