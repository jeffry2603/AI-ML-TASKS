# A returned value can be used for another calculation.
def cost(price, quantity):
    return price * quantity


def show_bill(amount):
    print("Bill in rupees", amount)


total = cost(15, 3) + cost(25, 2)
result = show_bill(total)
print("Change from 100", 100 - total)
print("What show_bill returned", result)  # None
