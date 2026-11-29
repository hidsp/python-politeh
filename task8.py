ALPHABET = "абвгдеёжзийклмнопрстуфхцчшщъыьэюя"

def encrypt(text, shift):
    # stroka kuda budem sobirat zashifrovanniy text
    result = ""
    
    for char in text:
        # snachala perevodim v nizhniy registr dlya poiska
        lower_char = char.lower()
        
        # proveryaem bukva li eto voobsche
        if lower_char in ALPHABET:
            # nahodim tekushiy index bukvy
            current_idx = ALPHABET.index(lower_char)
            # sdgivaem i ispolzuem ostatok ot deleniya dlya zakoltsovki
            new_idx = (current_idx + shift) % len(ALPHABET)
            new_char = ALPHABET[new_idx]
            
            # vozvrashaem zaglavniy registr esli original byl s bolshoy bukvy
            if char.isupper():
                result += new_char.upper()
            else:
                result += new_char
        else:
            # vsyakie zapyatie i probely ostavlyaem kak est
            result += char
            
    return result

def decrypt(text, shift):
    # rasshifrovka eto tot zhe sdvig tolko v obratnuyu storonu (minus)
    return encrypt(text, -shift)

def crack(text):
    # krutim cikl po vsem vozmozhnym sdvigam (ot 1 do dliny alfavita)
    for i in range(1, len(ALPHABET) + 1):
        print(f"Sdvig {i}: {decrypt(text, i)}")

def main():
    print(encrypt("аба", 1))                  # ожидается: бвб
    print(encrypt("Юля", 3))                  # ожидается: Бов
    print(encrypt("Привет, мир!", 5))         # ожидается: Фхнжйч, снх!
    print(decrypt("Фхнжйч, снх!", 5))         # ожидается: Привет, мир!
    print(decrypt(encrypt("Ёлка 2026", 10), 10)) # ожидается: Ёлка 2026
    
    print("\n--- Vzlom ---")
    crack("Цпцхф - дах стжш!")

if __name__ == "__main__":
    main()