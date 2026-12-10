import json

SAVE_FILE = r"C:\Users\rupok\OneDrive\Desktop\Coding\save.txt"

def make_hero(name):
    hero = {
        "name": name,
        "hp": 100,
        "attack": 10,
        "gold": 0,
        "level": 1
    }
    return hero

def save_game(hero, bag):
    save_data = {"hero": hero, "bag": bag}
    with open (SAVE_FILE, "w") as f:
        json.dump(save_data, f)

hero = make_hero("Zayan")
bag = ["dragon", "egg"]
save_game(hero, bag)

def load_game():
    with open (SAVE_FILE, "r") as read_file:
        save_data = json.load(read_file)
        return save_data["hero"], save_data["bag"]
loaded_hero, loaded_bag = load_game()
print(loaded_hero)
print(loaded_bag)
