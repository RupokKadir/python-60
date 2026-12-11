def set_discount(percent):
    if 0 <= percent <= 50:
        return percent
    raise ValueError("Discount must be between 0 and 50")

def main():
    try:
        discount = int(input("How much discount would you like to add?"))
        return discount
    except ValueError:
        print("You must enter a whole number")
