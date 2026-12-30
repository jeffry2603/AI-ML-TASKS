# Data types at a cafe
label = bytearray(b"A1")
window = memoryview(label)

# Each row contains a value and whether it can change in place.
samples = [
    (42, "immutable"),
    (18.50, "immutable"),
    (2 - 3j, "immutable"),
    (True, "immutable"),
    ("Coffee", "immutable"),
    (["Idli", "Vada"], "mutable"),
    (("Small", "Large"), "immutable"),
    (range(10, 16), "immutable"),
    ({"Tea": 15}, "mutable"),
    ({"Milk", "Sugar"}, "mutable"),
    (frozenset({"Cash", "Card"}), "immutable"),
    (b"Bill", "immutable"),
    (label, "mutable"),
    (window, "writable because it views a bytearray"),
    (None, "immutable")
]

for value, status in samples:
    print(value, type(value), status)

window[1] = ord("2")
print("Changed through the view", label)
print("Last letter", "Coffee"[-1])
print("Token numbers", list(range(10, 16)))
