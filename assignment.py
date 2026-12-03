stock = {"cumin": 9, "pepper": 7, "barberry": 5, "saffron": 3}
def read_amount(text):
    cleaned = text.strip()
    if not cleaned.isdigit():
        raise ValueError("amount must be a whole number")
    integer = int(cleaned)
    if integer < 1 or integer > 12:
        raise ValueError("amount must be from 1 to 12")
    return integer
assert read_amount(" 3 ") == 3
assert read_amount("12") == 12

def sell(stock, spice, amount):
    packs = stock[spice]
    if amount > packs:
        raise ValueError(f"only {packs} left")
    stock[spice] -= amount
test = {"cumin": 9, "pepper": 7}
sell(test, "cumin", 2)
assert test == {"cumin": 7, "pepper": 7}

def handle_line(stock, line):
    if line.count(":") != 1:
        raise ValueError("use the format 'spice: amount'")
    spice_part, amount_part = line.split(":")
    spice = spice_part.strip().lower()
    amount = read_amount(amount_part)
    sell(stock, spice, amount)
    return (spice, amount)
test = {"cumin": 9, "pepper": 7}
assert handle_line(test, " Cumin : 3") == ("cumin", 3)
assert test == {"cumin": 6, "pepper": 7}


stock = {"cumin": 9, "pepper": 7, "paprika": 5}
my_stock = stock.copy()
sold = {}
accepted = 0
rejected = 0

while True:
    sale = input("Enter sale: ")
    if sale.strip().lower() == "done":
        break

    try:
        spice, amount = handle_line(my_stock, sale)
        sold[spice] = sold.get(spice, 0) + amount
        accepted += 1
        print(f"{sale} -> sold")
    except ValueError as error:
        rejected += 1
        print(f"{sale} -> {error}")
    except KeyError as error:
        rejected += 1
        print(f"{sale} -> unknown spice {error}")

print(f"Accepted: {accepted}")
print(f"Rejected: {rejected}")

if len(sold) == 0:
    print("Sold: none")
else:
    items_list = []
    for key, value in sold.items():
        items_list.append(f"{key}: {value}")
    print(f"Sold: {', '.join(items_list)}")

    best = ""
    max_val = -1
    for key, value in sold.items():
        if value > max_val:
            max_val = value
            best = key
    print(f"Best seller: {best}")

empty = []
for key, value in my_stock.items():
    if value == 0:
        empty.append(key)

if len(empty) == 0:
    print("Out of stock: none")
else:
    print(f"Out of stock: {', '.join(empty)}")