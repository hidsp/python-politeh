#шифр цезаря
a=str(input("Введите слово: "))
b=int(input("Введите число: "))
l=len(a)
for i in range(l):
    n=ord(a[i])
    print(chr(n+b))