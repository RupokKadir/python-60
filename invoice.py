def line_total(unit_price, quantity):
    overall = unit_price * quantity
    return overall

def invoice_totals(line_totals):
    subtotal = 0
    for items_list in line_totals:
        subtotal += items_list
    tax_total = round(subtotal * 0.13, 2)
    total = round(subtotal + tax_total, 2)
    return round(subtotal,2), tax_total, total



def main():
    print("Press Enter on a blank name to finish")
    line_totals = []
    item_name = []
    item_quantity = []
    item_price = []
    while True:
        name = input("Enter item name: ")
        if not name.strip():
            break

        try:
            quantity_enable = int(input("Enter quantity: "))
            if quantity_enable < 0:
                print("No negative numbers: Try Again")
                continue
        except ValueError:
            print("Wrong Value: Try Again")
            continue

        try:
            price_enable = float(input("Enter price: "))
            if price_enable < 0:
                print("No negative numbers: Try Again")
                continue
        except ValueError:
            print("Wrong Value: Try Again")
            continue


        item_name.append(name)
        item_quantity.append(quantity_enable)
        item_price.append(price_enable)

        # DONE should be here.


        current_total = line_total(price_enable, quantity_enable)
        line_totals.append(current_total)
    count = 0
    while count < len(item_name):
        print("Item:", item_name[count])
        print("Quantity:", item_quantity[count])
        print(f"Price:, ${item_price[count]:.2f}")
        print("---")
        count += 1

    subtotal, tax_totals, grand_total = invoice_totals(line_totals)
    print(f"Subtotal: ${subtotal:.2f}")
    print(f"HST (13%):  ${tax_totals:.2f}")
    print(f"Total: ${grand_total:.2f}")

main()