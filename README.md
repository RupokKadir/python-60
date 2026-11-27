# Invoice Calculator

A command-line tool for small businesses in Ontario to create automated and item-based invoices with a 13% HST.

## Features
- Enter items one at a time (name, quantity, unit price)
- Detects bad inputs such as string inputs when it asks for an integer or float input
- Calculates subtotal, 13% HST and total

## How to run
1. Install Python 3.10+
2. Run: `python invoice.py`
3. Enter each item; press Enter on a blank name to finish

## Example
```
Enter item name: Coffee beans
Enter quantity: 2
Enter price: 14.50
...
Subtotal: $38.99
HST (13%): $5.07
Total: $44.06
```

## Tests
| Input | Expected | Result |
|---|---|---|
| Coffee beans 2 × 14.50, Mug 1 × 9.99 | 38.99 / 5.07 / 44.06 | ✅ |
| ______ | ______ | ______ |


| Input | Expected | Result |
|---|---|---|
|  Blank Enter straight away  |  0.00 / 0.00 / 0.00 | ✅ |
| ______ | ______ | ______ |


| Input | Expected | Result |
|---|---|---|
| Pen 0 × 2.50 | 0.00 / 0.00 / 0.00 | ✅ |
| ______ | ______ | ______ |


| Input | Expected | Result |
|---|---|---|
| Quantity "abc" | Error Message | ✅ |
| ______ | ______ | ______ |


| Input | Expected | Result |
|---|---|---|
| Price -5 | Error Message | ✅ |
| ______ | ______ | ______ |