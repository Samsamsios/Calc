def calculate_percentage(number, percent):
    return (number * percent) / 100

# Пример использования
number = float(input("Введите число: "))
percent = float(input("Введите процент: "))
result = calculate_percentage(number, percent)
print(f"{percent}% от {number} = {result}")