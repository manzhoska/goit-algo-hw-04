import sys
from colorama import Fore, Back, Style
from pathlib import Path
# Fore: BLACK, RED, GREEN, YELLOW, BLUE, MAGENTA, CYAN, WHITE, RESET.
# Back: BLACK, RED, GREEN, YELLOW, BLUE, MAGENTA, CYAN, WHITE, RESET.
# Style: DIM, NORMAL, BRIGHT, RESET_ALL

# print(Fore.RED + 'Це червоний текст')
# print(Fore.LIGHTRED_EX + 'Це текст на зеленому фоні')
# print(Style.RESET_ALL)
# print('Це звичайний текст після скидання стилю')

current_file_path = Path(input(""))
current_folder_path = current_file_path.parent

folder = Path(current_folder_path)
def get_folder_elements(folder, indent = ''):
    for item in folder.iterdir():
        try:
            if item.is_dir():
                print(Fore.RED, indent, item.name)
                get_folder_elements(item, indent = '\t')
            elif item.is_file():
                print(Fore.BLUE, indent + '\t', item.name)
        except FileExistsError:
            print("No file, pplease provide ")


get_folder_elements(folder)