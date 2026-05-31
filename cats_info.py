def get_cats_info(path):
    cats_info_list = []

    with open(path, 'r', encoding='UTF-8') as file:
        for line in file:
            cats_info = {}
            line = line.strip()
            cats_info['id'], cats_info["name"], cats_info["age"] = line.split(',')
            cats_info_list.append(cats_info)
    return cats_info_list

try:
    file_path = "./cats.txt"
    cat_info = get_cats_info(file_path)
    print(cat_info)
except FileNotFoundError:
    print(f"File wasn't found by path: {file_path}")