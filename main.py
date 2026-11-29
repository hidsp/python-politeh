import subprocess
import sys

def main():
    # krutim beskonechniy cikl poka ne nadoest
    while True:
        print("\n--- Menyu zadach ---")
        print("Vvedi nomer zadachi ot 1 do 12 chtoby zapustit ee")
        print("Vvedi 0 chtoby vyiti")
        
        choice = input("Tvoy vybor: ")
        
        # proveryaem chto vveli chislo a ne stroku
        if not choice.isdigit():
            print("Eto ne chislo, davay eshe raz")
            continue
            
        task_num = int(choice)
        
        # esli nol to vihodim iz cikla
        if task_num == 0:
            print("Vyhodim iz programmy. Udachi!")
            break
            
        # proveryaem chto nomer v nuzhnom diapazone
        if 1 <= task_num <= 12:
            file_name = f"task{task_num}.py"
            print(f"Zapuskayu {file_name}...\n")
            
            # tyt zovom podprocess i zhdem poka on otrabotaet
            # sys.executable eto put k tvoemu python iz okruzheniya
            try:
                subprocess.run([sys.executable, file_name])
            except FileNotFoundError:
                print(f"Oshibka: ne mogu nayti fayl {file_name}")
        else:
            print("Takoy zadachi net. Vvedi ot 1 do 10.")

if __name__ == "__main__":
    main()
    