def search_by_name(filename: str, word: str):
    expecting_name = True
    recipe_names = []

    with open(filename) as file:
        for line in file:
            part = line.strip()

            if expecting_name == True and word in part.lower():
                recipe_names.append(part)
                expecting_name = False
            else:
                if part == "":
                    expecting_name = True
    return recipe_names

def search_by_time(filename: str, prep_time: int):
    rec_name = ""
    expecting_time = False
    expecting_name = True
    recipe_list = []

    with open(filename) as file:
        for line in file:
            part = line.strip()

            if expecting_time == True: 
                if int(part) <= prep_time:
                    recipe_list.append(f"{rec_name}, preparation time {part} min")
                expecting_time = False

            if expecting_name == True:
                rec_name = part
                expecting_time = True
                expecting_name = False
            elif part == "":
                expecting_name = True
                expecting_time = False
    return recipe_list

def search_by_ingredient(filename: str, ingredient: str):
    rec_name = ""
    time = 0
    expecting_time = False
    expecting_name = True
    recipe_list = []

    with open(filename) as file:
        for line in file:
            part = line.strip()

            if expecting_time == True: 
                time = part
                expecting_time = False

            if expecting_name == True:
                rec_name = part
                expecting_time = True
                expecting_name = False
            elif part == "":
                expecting_name = True
                expecting_time = False

            if part == ingredient:
                recipe_list.append(f"{rec_name}, preparation time {time} min")
    return recipe_list

if __name__ == "__main__":
    if False:
        recipes_name = input("File Name: ")
        word_search = input("Word: ").lower()
        prepare = int(input("Time: "))
        ingredients = input("Ingredient: ")
    else:
        recipes_name = "recipes1.txt"
        word_search = "cake"
        prepare = 35
        ingredients = "eggs"

    found_recipes = search_by_name(recipes_name, word_search)
    for recipe in found_recipes:
        print(recipe)

    found_recipes = search_by_time(recipes_name, prepare)
    for recipe in found_recipes:
        print(recipe)

    found_recipes = search_by_ingredient(recipes_name, ingredients)
    for recipe in found_recipes:
        print(recipe)

# Write your solution here