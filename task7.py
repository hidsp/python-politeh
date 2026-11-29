def intersection(s1: list[int], s2: list[int]) -> list[int]:
    # sozdaem pystoy slovar dlya podscheta
    counts = {}
    
    # schitaem skolko raz vstrechaetsya kazhdoe chislo v s1
    for num in s1:
        if num in counts:
            counts[num] += 1 # plyusuem esli uzhe est
        else:
            counts[num] = 1  # inache sozdaem s edinichkoy
            
    # tyt budet nash otvet
    result = []
    
    # teper idem po vtoromu spisku s2
    for num in s2:
        # proveryaem est li chislo v slovare i ostalis li ego kopii
        if num in counts and counts[num] > 0:
            result.append(num) # zakidyvaem v otvet
            counts[num] -= 1   # minusuem schetchik
            
    return result

def main() -> None:
    # vvodnye dannye po zadache
    s1 = [1, 2, 3, 2]
    s2 = [2, 4, 2, 5]
    
    # printuem rezultat
    print(intersection(s1, s2))  # [2, 2]

if __name__ == "__main__":
    main()