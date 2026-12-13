def show_menu():
    print("==============================")
    print("       NUMPY LAB v1.0")
    print("==============================")

    print("1. Array Lab")
    print("2. Matrix Calculator")
    print("3. Statistics Lab")
    print("4. Filtering Engine")
    print("5. Random Lab")
    print("6. Array Transformer")
    print("0. Exit")

from Modules.array_lab import array_lab
from Modules.matrix_cal import matrix_cal
from Modules.stats_lab import stats_lab
from Modules.filtering_eng import filtering_eng
from Modules.rand_lab import rand_lab
from Modules.array_trans import array_trans

while True:
    show_menu()
    choice = input("Enter your choice: ")

    
    if choice == "1":   array_lab()
    elif choice == "2": matrix_cal()
    elif choice == "3": stats_lab()
    elif choice == "4": filtering_eng()
    elif choice == "5": rand_lab()
    elif choice == "6": array_trans()
    elif choice == "0":
        print("Exiting NumPy Lab...")
        break
    else:   print("Invalid choice!")
        
