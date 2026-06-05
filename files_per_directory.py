import sys
from colorama import Fore, Back, Style
from pathlib import Path
# Fore: BLACK, RED, GREEN, YELLOW, BLUE, MAGENTA, CYAN, WHITE, RESET.
# Back: BLACK, RED, GREEN, YELLOW, BLUE, MAGENTA, CYAN, WHITE, RESET.
# Style: DIM, NORMAL, BRIGHT, RESET_ALL


if len(sys.argv) < 2:
    # setting current directory as a path
    current_file_path = ''
else:
    current_file_path = Path(sys.argv[1])

folder = Path(current_file_path)
def get_folder_elements(folder, indent = ''):
    for item in folder.iterdir():
        try:
            if item.is_dir():
                # Folders are coloured in RED
                print(Fore.RED, indent, item.name)
                get_folder_elements(item, indent = '\t')
            elif item.is_file():
                # Files are coloured in BLUE
                print(Fore.BLUE, indent + '\t', item.name)
        except FileExistsError:
            print("No file, please provide at least one file to the folder")

get_folder_elements(folder)