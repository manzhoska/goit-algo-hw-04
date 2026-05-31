
def total_salary(path):
    try:
        with open(path, 'r', encoding='utf-8') as file:
            total = 0
            average = 0
            count = 0
            for line in file:
                #split lines by , and get clean salary number:
                lst = line.split(',')
                val = lst[-1].strip()
                
                #calculations:
                total += int(val)
                count += 1
                average = int(total / count)
            return total, average
    except FileNotFoundError:
        print(f"Перевірте вірність шляху до файла. Файл не знайдено за цим шляхом: {path}")

                

try:
    total, average = total_salary('./salaries.txt')
    print(f"Загальна сума заробітної плати: {total}, Середня заробітна плата: {average}")    
except TypeError:
    print("Функція повернула неправильне значення (None або не список)")