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

def main():
    items = []
    while True:
        user_input = input("Item to add (Enter to finish): ")
        if not user_input.strip():
            break
        print(add_item(items, user_input))
    print(show_bag(items))

