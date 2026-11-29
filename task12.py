
word = input("Введите слово: ").lower()
letter = input("Введите букву: ").lower()
for ch in word:
    if ch == letter:
        print("Есть")
        break
else:
    print("Такой буквы нет")
print()
n = int(input("Введите число n (>= 2): "))  
if n < 2:
    print("Число должно быть >= 2")
else:
    for i in range(2, n):
        if n % i == 0:
            print("Составное число")
            break
    else:
        print("Простое число")
print()
s = int(input("Введите число для угадывания: "))
attempts = 3
while attempts > 0:
    guess = int(input("Угадайте число: "))
    if guess == s:
        print("Угадали!")
        break
    attempts -= 1
    if attempts > 0:
        print(f"Не угадали. Осталось попыток: {attempts}")
else:
    print("Попытки закончились. Вы не угадали.")
