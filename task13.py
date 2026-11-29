def bukv(text, shift):
    alphabet = "абвгдеёжзийклмнопрстуфхцчшщъыьэюя"
    result = ""

    for letter in text:
        if letter in alphabet:
            number = alphabet.index(letter)
            new_number = (number + shift) % len(alphabet)
            result += alphabet[new_number]
        else:
            result += letter

    return result


if __name__ == "__main__":
    text = input("Введите текст маленькими русскими буквами: ")
    shift = int(input("Введите сдвиг: "))

    print("Зашифрованный текст:", bukv(text, shift))
