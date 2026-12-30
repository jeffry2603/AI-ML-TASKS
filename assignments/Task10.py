# Unpack a fixed order record.
order = (307, "Filter coffee", 2)
token, drink, cups = order
print("Token", token)
print("Prepare", cups, "cups of", drink)
print("Drink from index 1", order[1])

served = ("Tea", "Coffee", "Tea", "Tea", "Milk")
print("Tea orders", served.count("Tea"))
print("First coffee index", served.index("Coffee"))
