# Prepare a sales summary.
item = "  ginger tea  ".strip()
bills = [45, 30, 85, 35]
average = sum(bills) / len(bills)

print(item.title(), item.upper(), item.lower())
print(item.capitalize(), item.split(), item.replace("ginger", "lemon"))
print("Sales", sum(bills), "Lowest", min(bills), "Highest", max(bills))
print("In order", sorted(bills))
print("Average", round(average, 2), "Whole rupees", int(average))
print("Whole number?", average.is_integer())
print("Fraction", average.as_integer_ratio(), "Hex", average.hex())

cups = 37
print("Full trays and loose cups", divmod(cups, 6))
print("Distance from target", abs(cups - 50))
print("Square", pow(cups, 2))
print(bin(cups), oct(cups), hex(cups))
print(float(cups), str(cups), cups.bit_length(), bin(cups).count("1"))
