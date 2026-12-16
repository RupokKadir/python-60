import random
import json

SAVE_FILE = r"C:\Users\rupok\OneDrive\Desktop\Coding\save.txt"

# ---------- Day 9: bag ----------
def add_item(bag, item):
    if item.isdigit():
        return "Items cannot be numbers"
    if len(bag) >= 5:
        return "Bag full"
    bag.append(item)
    return f"Added {item}"


def remove_item(bag, item):
    if item not in bag:
        return f"No {item} in bag"
    bag.remove(item)
    return f"Removed {item}"


def show_bag(bag):
    if not bag:
        return "The bag is empty"
    bag_list = ""
    bag_count = 1
    for i in bag:
        bag_list += f"{bag_count}. {i}\n"
        bag_count += 1
    return bag_list

# ---------- Day 10: hero ----------
def make_hero(name):
    hero = {
        "name": name,
        "hp": 100,
        "attack": 10,
        "gold": 0,
        "level": 1
    }
    return hero

def level_up(hero):
    hero["level"] += 1
    hero["hp"] += 20
    hero["attack"] += 5
    return hero["level"]

def show_stats(hero):
    return (f"Name: {hero['name']}\nHP: {hero['hp']}\nAttack: {hero['attack']}\nGold: {hero['gold']}\nLevel: {hero['level']}")

# ---------- Day 11: health bar ----------
def health_bar(hp, max_hp):
    filled = int((hp/max_hp) * 10)
    empty = 10-filled
    bar = "#" * filled + "-" * empty
    return f"[{bar}] {hp}/{max_hp}"

# ---------- Day 12: dice, attack, loot ----------
def roll_dice(sides):
    random_dice =  random.randint(1, sides)
    return random_dice

def attack(hero):
    roll = roll_dice(6)
    damage = hero["attack"] + roll
    if roll == 1:
        return 0
    elif roll == 6:
        return damage * 2
    else:
        return damage

def loot_drop():
    loot = ["potion", "sword", "dragon egg"]
    weights = [70, 25, 5]
    item = random.choices(loot, weights)[0]
    return item

# ---------- Day 13: save / load ----------
def save_game(hero, bag):
    save_data = {"hero": hero, "bag": bag}
    with open (SAVE_FILE, "w") as f:
        json.dump(save_data, f)

def load_game():
    with open (SAVE_FILE, "r") as read_file:
        save_data = json.load(read_file)
        return save_data["hero"], save_data["bag"]

#below is the actual logic

def main():
    print("Placeholder")
    input_name = input("What is your name? ")
    hero = make_hero(input_name)
    enemy = {"name": "goblin", "hp": 60, "max_hp": 60}
    bag = []
    while True:
        command = input("> ")
        if command == "quit":
            print("Game Ended")
            break
        elif command == "attack":
            damage = attack(hero)
            enemy["hp"] -= damage
            print(f"You hit the goblin for {damage} damage.")
            if enemy["hp"] <= 0:
                print("You defeated the goblin!")
                prize = loot_drop()
                print(f"You won the prize for {prize}")
                print(add_item(bag, prize))
                print("enemy respawning....")
                enemy["hp"] = enemy["max_hp"]
            print(health_bar(enemy["hp"], enemy["max_hp"]))
        elif command == "bag":
            inventory = show_bag(bag)
            print(inventory)
        elif command == "stats":
            stats = show_stats(hero)
            print(stats)
        elif command == "enemy":
            enemy_stats = health_bar(enemy["hp"], enemy["max_hp"])
            print(enemy_stats)
        else:
            print("Placeholder error") # Don't we need to try and except?
main()

def heal(hero, bag):
    




