import math

def calculator():
    print("Расширенный калькулятор")
    print("Доступные операции: +, -, *, /, ^ (возведение в степень), sqrt (квадратный корень), % (процент), ! (факториал)")
    print("Для выхода введите 'q'")

    while True:
        operation = input("\nВведите операцию (или 'q' для выхода): ").strip().lower()

        if operation == 'q':
            print("Программа завершена.")
            break

        if operation in ['+', '-', '*', '/', '^', '%']:
            try:
                num1 = float(input("Введите первое число: "))
                if operation != '%':
                    num2 = float(input("Введите второе число: "))
            except ValueError:
                print("Ошибка: введите числовые значения!")
                continue

            if operation == '+':
                result = num1 + num2
            elif operation == '-':
                result = num1 - num2
            elif operation == '*':
                result = num1 * num2
            elif operation == '/':
                if num2 == 0:
                    print("Ошибка: деление на ноль!")
                    continue
                result = num1 / num2
            elif operation == '^':
                result = num1 ** num2
            elif operation == '%':
                result = num1 * (num2 / 100)
            print(f"Результат: {result}")

        elif operation == 'sqrt':
            try:
                num = float(input("Введите число: "))
                if num < 0:
                    print("Ошибка: квадратный корень из отрицательного числа невозможен!")
                    continue
                result = math.sqrt(num)
                print(f"Результат: {result}")
            except ValueError:
                print("Ошибка: введите числовое значение!")
                continue

        elif operation == '!':
            try:
                num = int(input("Введите целое число: "))
                if num < 0:
                    print("Ошибка: факториал отрицательного числа не определён!")
                    continue
                result = math.factorial(num)
                print(f"Результат: {result}")
            except ValueError:
                print("Ошибка: введите целое число!")
                continue

        else:
            print("Ошибка: неизвестная операция! Доступные: +, -, *, /, ^, sqrt, %, !")

if __name__ == "__main__":
    calculator()