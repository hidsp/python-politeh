# --- Задача 1: Вывод строки 10 раз ---
text = input("Введите любую строку: ")
for i in range(1, 11):
    print(f"{i}. {text}")

print("-" * 20)

# --- Задача 2: 10 чисел и сумма тех, что >= 10 ---
print("Сейчас нужно будет ввести 10 чисел.")
sum_greater_ten = 0

for _ in range(10):
    num = float(input("Введите число: "))
    if num >= 10:
        sum_greater_ten += num

print(f"Сумма чисел, которые больше или равны 10: {sum_greater_ten}")

print("-" * 20)

# --- Задача 3: Суммы чисел ---
# Сумма всех чисел от 1 до 100
sum_100 = sum(range(1, 101))
print(f"Сумма всех чисел от 1 до 100: {sum_100}")

# Сумма четных от 1 до заданного n
n = int(input("Введите число n для подсчета четных: "))
# range(старт, стоп, шаг). Шагаем по 2 начиная с двойки.
sum_even = sum(range(2, n + 1, 2))
print(f"Сумма четных чисел от 1 до {n}: {sum_even}")

print("-" * 20)

# --- Задача 4: Факториал числа n ---
n_fact = int(input("Введите число n для вычисления факториала: "))
factorial = 1

# Умножаем factorial на каждое число от 1 до n
for i in range(1, n_fact + 1):
    factorial *= i

print(f"{n_fact}! = {factorial}")   