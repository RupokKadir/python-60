def line_total(unit_price, quantity):
    amount = unit_price * quantity
    return amount

def invoice_totals(line_totals):
    subtotal = 0
    for line_amount in line_totals:
        subtotal += line_amount
    tax_total = round(subtotal * 0.13, 2)
    total = round(subtotal + tax_total, 2)
    return round(subtotal,2), tax_total, total



def main():
    print("Press Enter on a blank name to finish")
    line_totals = []
    item_names = []
    item_quantities = []
    item_prices = []
    while True:
        name = input("Enter item name: ")
        if not name.strip():
            break

        try:
            new_quantity = int(input("Enter quantity: "))
            if new_quantity < 0:
                print("No negative numbers: Try Again")
                continue
        except ValueError:
            print("Wrong Value: Try Again")
            continue

        try:
            unit_price = float(input("Enter price: "))
            if unit_price < 0:
                print("No negative numbers: Try Again")
                continue
        except ValueError:
            print("Wrong Value: Try Again")
            continue


        item_names.append(name)
        item_quantities.append(new_quantity)
        item_prices.append(unit_price)

        # DONE should be here.


        line_amount = line_total(unit_price, new_quantity)
        line_totals.append(line_amount)
    index = 0
    while index < len(item_names):
        print("Item:", item_names[index])
        print("Quantity:", item_quantities[index])
        print(f"Price:, ${item_prices[index]:.2f}")
        print("---")
        index += 1

    subtotal, tax, grand_total = invoice_totals(line_totals)
    print(f"Subtotal: ${subtotal:.2f}")
    print(f"HST (13%):  ${tax:.2f}")
    print(f"Total: ${grand_total:.2f}")

main()
