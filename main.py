def show_menu():
    print("\n\n\n\n1NUMPY LAB v1.0")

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
from Modules.array_lab import devTest


current_array = None

 
while True:
    show_menu()
    choice = input("Enter your choice: ")

    
    if choice == "1":   current_array = array_lab(current_array)
    elif choice == "2": matrix_cal(current_array)
    elif choice == "3": stats_lab(current_array)
    elif choice == "4": current_array = filtering_eng(current_array)
    elif choice == "5": current_array = rand_lab(current_array)
    elif choice == "6": current_array = array_trans(current_array)
    elif choice == "0":
        print("Exiting NumPy Lab...")
        break
    else:   devTest()
        
        