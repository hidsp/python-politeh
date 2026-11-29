ALPHABET = "абвгдеёжзийклмнопрстуфхцчшщъыьэюя"

def encrypt(text, shift):
    # tyt budem kopit nash zashifrovanniy text
    result = ""
    
    for char in text:
        # delaem malenkoy chtoby nayti v alfavite
        lower_char = char.lower() 
        
        # proveryaem bukva li eto voobshe
        if lower_char in ALPHABET:
            # nahodim index i sdgivaem cherez ostatok ot deleniya (chtoby zakolcevat)
            curr_idx = ALPHABET.index(lower_char)
            new_idx = (curr_idx + shift) % len(ALPHABET)
            new_char = ALPHABET[new_idx]
            
            # vozvrashaem zaglavnuyu esli originally byla bolshaya
            if char.isupper():
                result += new_char.upper()
            else:
                result += new_char
        else:
            # zapyatie, probely i cifry skipaem i prosto kleim
            result += char
            
    return result

def decrypt(text, shift):
    # rasshifrovka eto tot zhe encrypt tolko idyom v obratnuyu storonu (minus)
    return encrypt(text, -shift)

def crack(text):
    # krutim cikl po vsem vozmozhnym sdvigam
    for i in range(1, len(ALPHABET) + 1):
        # printuem vse chtoby glazami nayti pashalku
        print(f"Sdvig {i}: {decrypt(text, i)}")

def main():
    # proverochki iz zadaniya
    print(encrypt("абв", 1))                  # ojidaem: бвг
    print(encrypt("Юля", 3))                  # ojidaem: Бов
    print(encrypt("Привет, мир!", 5))         # ojidaem: Фхнжйч, снх!
    print(decrypt("Фхнжйч, снх!", 5))         # ojidaem: Привет, мир!
    print(decrypt(encrypt("Ёлка 2026", 10), 10)) # ojidaem: Ёлка 2026
    
    print("\n--- Pytayemsya vzlomat ---")
    crack("Цпцхф - дщх стжшш!") # tochnaya stroka so vtorogo skrina

if __name__ == "__main__":
    main()