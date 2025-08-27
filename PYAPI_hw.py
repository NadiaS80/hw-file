
# Задача 1

def get_cook_book(file_path):
    """
    Reads a recipe file and converts it into a dictionary representing a cookbook.

    Args:
        file_path (str): The path to the recipe file.

    Returns:
        dict: A dictionary where each key is a dish name and the value is a list
              of ingredients. Each ingredient is represented as a dictionary with
              keys: 'ingredient_name', 'quantity', and 'measure'.
    """
    cook_book = {}
    with open(file_path, encoding="utf-8") as f:
        lines = f.readlines()
        position = 0
        while position < len(lines):
            dish_name = lines[position].strip()
            position += 1
            count = int(lines[position])
            position += 1
            ingridients_list = []
            for line in lines[position:(position + count)]:
                ingridient_dict = {
                    'ingredient_name': None, 
                    'quantity': None, 
                    'measure': None
                }
                ingridient_dict['ingredient_name'] = line.split(' | ')[0]
                ingridient_dict['quantity'] = int(line.split(' | ')[1])
                ingridient_dict['measure'] = line.split(' | ')[2].strip()
                ingridients_list.append(ingridient_dict)
            cook_book[dish_name] = ingridients_list
            position += count
            if position < len(lines) and lines[position].strip() == '':
                position += 1
    return cook_book


print(get_cook_book(r"C:\api_files_home\hw_recipes\recipes.txt"))



# Задача 2

def get_shop_list_by_dishes(dishes, person_count):
    """
    Generates a shopping list with total ingredient quantities for the given dishes.

    Args:
        dishes (list): List of dish names to include.
        person_count (int): Number of people to serve.

    Returns:
        dict: A dictionary where each key is an ingredient name and the value is
              a dictionary with 'measure' and 'quantity' adjusted for person_count.
    """
    cook_book = get_cook_book(r"C:\api_files_home\hw_recipes\recipes.txt")
    result_dict = {}
    for dish in dishes:
        for ingridient in cook_book[dish]:
            quantity = ingridient['quantity'] * person_count
            if ingridient['ingredient_name'] not in result_dict:
                result_dict[ingridient['ingredient_name']] = {
                    'measure': ingridient['measure'], 
                    'quantity': quantity
                }            
            else:
                result_dict[ingridient['ingredient_name']]['quantity'] += quantity 
    return result_dict


print(get_shop_list_by_dishes(['Запеченный картофель', 'Омлет', 'Фахитос'], 9))



# Задача 3

def union(info1, info2, info3, new_file0):
    """
    Merges multiple text files into a single file, sorted by number of lines.

    Each file's content is preceded by its name and line count on two separate lines.

    Args:
        info1 (list): List containing file path and file name for the first file.
        info2 (list): List containing file path and file name for the second file.
        info3 (list): List containing file path and file name for the third file.
        new_file0 (str): Path for the resulting merged file.

    Returns:
        str: Path to the resulting merged file.
    """
    with open(info1[0], encoding="utf-8") as f1:
        f1_lines = f1.readlines()
        f1_len = len(f1_lines)
        info1.append(f1_len)
        info1.append(f1_lines)
    with open(info2[0], encoding="utf-8") as f2:
        f2_lines = f2.readlines()
        f2_len = len(f2_lines)
        info2.append(f2_len)
        info2.append(f2_lines)
    with open(info3[0], encoding="utf-8") as f3:
        f3_lines = f3.readlines()
        f3_len = len(f3_lines)
        info3.append(f3_len)
        info3.append(f3_lines)
    sort_tuple = (sorted((info1, info2, info3), key=lambda x: x[2]))
    with open(new_file0, 'w', encoding="utf-8") as f:
        for object_ in sort_tuple:
            f.write(f'{object_[1]}\n{object_[2]}\n')
            f.writelines(object_[3])
            f.writelines('\n')
    return new_file0



print(union(
    [r"C:\api_files_home\hw_recipes\1.txt", '1.txt'],
    [r"C:\api_files_home\hw_recipes\2.txt", '2.txt'],
    [r"C:\api_files_home\hw_recipes\3.txt", '3.txt'],
    r"C:\api_files_home\hw_recipes\new_file0.txt"
))




# Задача 3 - Вариант 2 (расширенный)

def union_extended(new_file0, *args):
    """
    Merges multiple text files into a single file, sorted by number of lines.

    Args:
        new_file0 (str): Path for the resulting merged file.
        *args: Any number of lists, each containing a file path and file name.

    Returns:
        str: Path to the resulting merged file.
    """
    list_args = []
    for arg in args:
        arg_list = []
        arg_list += arg
        with open(arg[0], encoding="utf-8") as a1:
            a1_lines = a1.readlines()
            a1_len = len(a1_lines)
            arg_list.append(a1_len)
            arg_list.append(a1_lines)
        list_args.append(arg_list)


    sort_tuple = (sorted((list_ for list_ in list_args), key=lambda x: x[2]))
    with open(new_file0, 'w', encoding="utf-8") as f:
        for object_ in sort_tuple:
            f.write(f'{object_[1]}\n{object_[2]}\n')
            f.writelines(object_[3])
            f.write('\n')
    return new_file0

print(union_extended(
    r"C:\api_files_home\hw_recipes\new_file0.txt",
    [r"C:\api_files_home\hw_recipes\1.txt", '1.txt'],
    [r"C:\api_files_home\hw_recipes\2.txt", '2.txt'],
    [r"C:\api_files_home\hw_recipes\3.txt", '3.txt']
))
