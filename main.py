import os
import subprocess
import sys

def main():
    # krutim beskonechniy cikl poka ne nadoest
    while True:
        available_tasks = [
            task_num
            for task_num in range(1, 19)
            if os.path.isfile(f"task{task_num}.py") and os.path.getsize(f"task{task_num}.py") > 0
        ]
        print("\n--- Menyu zadach ---")
        print(f"Vvedi nomer zadachi ({', '.join(map(str, available_tasks))}) chtoby zapustit ee")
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
        if task_num in available_tasks:
            file_name = f"task{task_num}.py"
            print(f"Zapuskayu {file_name}...\n")
            
            # tyt zovom podprocess i zhdem poka on otrabotaet
            # sys.executable eto put k tvoemu python iz okruzheniya
            try:
                subprocess.run([sys.executable, file_name])
            except FileNotFoundError:
                print(f"Oshibka: ne mogu nayti fayl {file_name}")
        else:
            print("Takoy zadachi net ili ona poka ne zapolnena.")

if __name__ == "__main__":
    main()
    