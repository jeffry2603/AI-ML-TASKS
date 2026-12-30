# Update the menu and calculate the new prices.
menu = [{"dish": "Dosa", "price": 60}, {"dish": "Pongal", "price": 45}]
special = menu[1]
print("Fields", list(special.keys()))
print("Values", list(special.values()))
print("Offer", special.get("discount", 0))
special.update({"discount": 5, "price": 50})

for key, value in special.items():
    print(key, value)

for dish in menu:
    amount = dish["price"] - dish.get("discount", 0)
    print(dish["dish"], round(float(amount), 2))

print("Expired discount", special.pop("discount"))
print("Menu after offer", menu)
