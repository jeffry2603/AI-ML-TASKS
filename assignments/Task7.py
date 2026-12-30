# Check which ingredients we still need.
stock = {"milk", "coffee", "cocoa"}
recipe = {"milk", "tea", "ginger"}
stock.add("tea")
stock.remove("cocoa")

print("Available for recipe", sorted(recipe & stock))
print("Shopping list", sorted(recipe - stock))
print("All ingredients", sorted(recipe | stock))
